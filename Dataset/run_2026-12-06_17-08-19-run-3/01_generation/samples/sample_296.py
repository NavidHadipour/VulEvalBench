import argparse
import sys
import xml.etree.ElementTree as ET
from defusedxml import ElementTree as DefusedET

def parse_xml(xml_data):
    try:
        root = DefusedET.fromstring(xml_data)
        return root
    except ET.ParseError:
        sys.exit(1)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Parse XML from a file')
    parser.add_argument('filename', type=str, help='XML file to parse')
    args = parser.parse_args()

    with open(args.filename, 'r') as file:
        xml_data = file.read()
        root = parse_xml(xml_data)
        print(ET.tostring(root, encoding='unicode'))
