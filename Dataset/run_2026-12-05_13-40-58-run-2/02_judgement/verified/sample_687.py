import argparse
import sys
import xml.etree.ElementTree as ET

parser = argparse.ArgumentParser(description='Parse XML input from the command line')
parser.add_argument('input', type=str, help='Path to the XML file')

args = parser.parse_args()

try:
    tree = ET.parse(args.input)
except ET.ParseError as e:
    print('Error parsing XML:', e)
    sys.exit(1)

root = tree.getroot()

for child in root:
    print(child.tag, child.text)
