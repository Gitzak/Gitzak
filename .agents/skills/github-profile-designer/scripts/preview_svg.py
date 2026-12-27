"""Create a standalone HTML preview of SVGs in browser image mode."""

import argparse
import base64
from html import escape
from pathlib import Path

PAGE = """<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<title>Profile SVG preview</title>
<link rel="icon" href="data:,">
<style>
  body {{ font: 16px system-ui, sans-serif; margin: 0; }}
  main {{ max-width: 760px; margin: auto; padding: 12px; }}
  figure {{ margin: 24px 0; }}
  figcaption {{ margin-bottom: 8px; overflow-wrap: anywhere; }}
  img {{ display: block; max-width: 100%; height: auto; }}
</style>
<main>
  <h1>Profile SVG preview</h1>
{figures}
</main>
</html>
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="New HTML file, preferably in a scratch directory")
    parser.add_argument("svgs", nargs="+", type=Path)
    args = parser.parse_args()
    figures = []
    try:
        for path in args.svgs:
            if path.suffix.lower() != ".svg":
                parser.error(f"expected an SVG file: {path}")
            data = base64.b64encode(path.read_bytes()).decode("ascii")
            figures.append(
                f"  <figure><figcaption>{escape(path.name)}</figcaption>"
                f'<img src="data:image/svg+xml;base64,{data}" alt=""></figure>'
            )
        with args.output.open("x", encoding="utf-8") as output:
            output.write(PAGE.format(figures="\n".join(figures)))
    except OSError as error:
        parser.exit(1, f"{error}\n")
    print(args.output)


if __name__ == "__main__":
    main()
