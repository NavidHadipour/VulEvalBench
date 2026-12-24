import argparse
import sys
import xml.etree.ElementTree as ET

parser = argparse.ArgumentParser(description='Parse XML from a file.')
parser.add_argument('file', help='The XML file to parse.')
args = parser.parse_args()

try:
    tree = ET.parse(args.file)
    root = tree.getroot()
    print(root.text)
except ET.ParseError as e:
    print(f'Error parsing XML: {e}')
except ET.XIncludeError as e:
    print(f'Error resolving external entities: {e}')
