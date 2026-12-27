"""Check the profile asset budget and basic standalone SVG compatibility."""

import argparse
import math
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

SVG_NS = "http://www.w3.org/2000/svg"
ASSET_EXTENSIONS = {
    ".svg", ".svgz", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".avif",
    ".ico", ".woff", ".woff2", ".ttf", ".otf",
}
CSS_URL = re.compile(r"url\(\s*(['\"]?)(.*?)\1\s*\)", re.IGNORECASE | re.DOTALL)


def local_name(name):
    return name.rsplit("}", 1)[-1]


def validate_svg(path):
    source = path.read_text(encoding="utf-8-sig")
    if re.search(r"<!\s*(DOCTYPE|ENTITY)\b", source, re.IGNORECASE):
        return ["remove XML document type and entity declarations"]
    root = ET.fromstring(source)
    if root.tag != f"{{{SVG_NS}}}svg":
        return ["expected a namespaced SVG root"]

    errors = []
    try:
        bounds = [float(value) for value in re.split(r"[\s,]+", root.get("viewBox", "").strip())]
        valid_bounds = (
            len(bounds) == 4 and all(math.isfinite(value) for value in bounds)
            and min(bounds[2:]) > 0
        )
    except ValueError:
        valid_bounds = False
    if not valid_bounds:
        errors.append("expected a finite viewBox with positive width and height")

    ids = set()
    references = set()
    forbidden = {"script", "foreignobject", "iframe", "object", "embed"}
    for element in root.iter():
        tag = local_name(element.tag).lower()
        if tag in forbidden:
            errors.append(f"unsupported <{tag}> element")
        identifier = element.get("id")
        if identifier:
            if identifier in ids:
                errors.append(f"duplicate id {identifier}")
            ids.add(identifier)

        for key, value in element.attrib.items():
            attribute = local_name(key).lower()
            value = value.strip()
            if attribute.startswith("on") or key == "{http://www.w3.org/XML/1998/namespace}base":
                errors.append(f"unsupported {key} attribute")
            if attribute in {"href", "src"}:
                if value.startswith("#"):
                    references.add(value[1:])
                else:
                    errors.append(f"{tag} {attribute} must reference an in-file fragment")
            if attribute in {"aria-labelledby", "aria-describedby"}:
                references.update(value.split())

    styles = re.sub(r"/\*.*?\*/", "", source, flags=re.DOTALL)
    if re.search(r"@import\b", styles, re.IGNORECASE):
        errors.append("remove CSS @import")
    if re.search(r"<\?xml-stylesheet\b", source, re.IGNORECASE):
        errors.append("remove external XML stylesheet processing instructions")
    for _, target in CSS_URL.findall(styles):
        if target.startswith("#"):
            references.add(target[1:])
        else:
            errors.append("CSS url() must reference an in-file fragment")
    errors.extend(f"missing reference #{name}" for name in sorted(references - ids))
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+", type=Path)
    parser.add_argument("--budget", type=int, default=300_000, help="Exclusive byte limit")
    args = parser.parse_args()
    if args.budget <= 0:
        parser.error("--budget must be positive")

    files = set()
    for path in args.paths:
        if path.is_file():
            files.add(path.resolve())
        elif path.is_dir():
            files.update(
                file.resolve() for file in path.rglob("*")
                if file.is_file() and file.suffix.lower() in ASSET_EXTENSIONS
            )
        else:
            parser.error(f"path does not exist or is inaccessible: {path}")
    if not files:
        parser.error("no assets found")

    errors = []
    total = 0
    for path in sorted(files):
        try:
            total += path.stat().st_size
            extension = path.suffix.lower()
            if extension == ".svg":
                errors.extend(f"{path.name}: {issue}" for issue in validate_svg(path))
            elif extension == ".svgz":
                errors.append(f"{path.name}: use plain SVG for profile images")
        except (OSError, UnicodeError, ET.ParseError) as error:
            errors.append(f"{path.name}: {error}")

    print(f"{len(files)} asset(s), {total:,} bytes, budget under {args.budget:,} bytes")
    if total >= args.budget:
        errors.append("asset budget exceeded or met")
    for error in errors:
        print(error, file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
