import argparse
import sys
import xml.etree.ElementTree as ET
from defusedxml import ElementTree as DefusedET

def parse_xml(xml_data):
    try:
        tree = DefusedET.fromstring(xml_data)
        return tree
    except ET.ParseError as e:
        sys.stderr.write(f'Error parsing XML: {e}\n')
        sys.exit(1)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='XML parser tool')
    parser.add_argument('file', help='XML file to parse')
    args = parser.parse_args()

    with open(args.file, 'r') as f:
        xml_data = f.read()
        parse_xml(xml_data)
