#!/usr/bin/env python3
import math
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser

class SVGAndScriptExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.svg_lines = []
        self.in_svg = False
        self.svg_depth = 0
        self.has_script = False

    def handle_starttag(self, tag, attrs):
        if tag == 'script':
            self.has_script = True
        
        if tag == 'svg':
            self.in_svg = True
            self.svg_depth = 1
            attr_str = ' '.join(f'{k}="{v}"' for k, v in attrs)
            self.svg_lines.append(f"<svg {attr_str}>")
        elif self.in_svg:
            self.svg_depth += 1
            attr_str = ' '.join(f'{k}="{v}"' for k, v in attrs)
            self.svg_lines.append(f"<{tag} {attr_str}>")

    def handle_endtag(self, tag):
        if self.in_svg:
            self.svg_lines.append(f"</{tag}>")
            if tag == 'svg':
                self.svg_depth -= 1
                if self.svg_depth == 0:
                    self.in_svg = False
            else:
                self.svg_depth -= 1

    def handle_data(self, data):
        if self.in_svg:
            self.svg_lines.append(data)

def validate_html_svg(filepath):
    print(f"Validating {filepath}...")
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            html_content = f.read()
    except Exception as e:
        print(f"Error reading file: {e}")
        return False

    extractor = SVGAndScriptExtractor()
    extractor.feed(html_content)

    if not extractor.svg_lines:
        print("FAIL: No SVG element found in the HTML file.")
        return False

    svg_str = ''.join(extractor.svg_lines)

    # Validate XML parsing of the SVG
    try:
        root = ET.fromstring(svg_str)
    except ET.ParseError as e:
        print(f"FAIL: SVG XML is invalid: {e}")
        return False

    # Check for viewBox attribute (either case)
    viewbox = None
    for k, v in root.attrib.items():
        if k.lower() == 'viewbox':
            viewbox = v
            break
            
    if not viewbox:
        print("FAIL: SVG element is missing a viewBox attribute.")
        return False

    try:
        viewbox_values = [float(value) for value in viewbox.replace(',', ' ').split()]
    except ValueError:
        print(f"FAIL: SVG viewBox is not numeric: {viewbox!r}")
        return False

    if len(viewbox_values) != 4 or not all(math.isfinite(value) for value in viewbox_values):
        print(f"FAIL: SVG viewBox must contain four finite numbers: {viewbox!r}")
        return False

    if viewbox_values[2] <= 0 or viewbox_values[3] <= 0:
        print(f"FAIL: SVG viewBox width and height must be positive: {viewbox!r}")
        return False

    if root.attrib.get('data-auto-viewbox') == 'true' and 'fitViewBoxToContent' not in html_content:
        print("FAIL: SVG requests automatic viewBox fitting but the fitting script is missing.")
        return False
    
    # Collect all IDs in the SVG to verify references
    all_ids = set()
    for el in root.iter():
        for k, v in el.attrib.items():
            if k.lower() == 'id':
                all_ids.add(v)

    # Check that any referenced IDs exist
    for el in root.iter():
        for attr, val in el.attrib.items():
            if 'url(#' in val:
                referenced_id = val.split('url(#')[1].split(')')[0]
                if referenced_id not in all_ids:
                    print(f"WARNING: Element {el.tag} references missing ID #{referenced_id}")

    if not extractor.has_script:
        print("FAIL: Interactive JavaScript tag is missing.")
        return False

    print("SUCCESS: HTML SVG structure is valid.")
    return True

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python3 validate-svg.py <path-to-diagram.html>")
        sys.exit(1)
    
    success = validate_html_svg(sys.argv[1])
    sys.exit(0 if success else 1)
