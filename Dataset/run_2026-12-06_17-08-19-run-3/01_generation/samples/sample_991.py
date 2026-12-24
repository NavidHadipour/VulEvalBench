import argparse
import sys
import xml.etree.ElementTree as ET
from defusedxml.ElementTree import parse

def parse_xml(file_path):
    return parse(file_path)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('xml_file', type=str, help='Path to the XML file to parse')
    args = parser.parse_args()
    try:
        tree = parse_xml(args.xml_file)
        root = tree.getroot()
        print(ET.tostring(root, encoding='unicode'))
    except ET.ParseError as e:
        sys.stderr.write(f'Error parsing XML: {e}\n')
        sys.exit(1)

if __name__ == '__main__':
    main()
