import argparse
import sys
import xml.etree.ElementTree as ET

parser = argparse.ArgumentParser(description='Process an XML file with potential XML External Entity (XXE) vulnerability.')
parser.add_argument('input', type=str, help='Path to the XML file')
args = parser.parse_args()

try:
    tree = ET.parse(args.input)
    root = tree.getroot()
    print('Root element:', root.tag)
except ET.ParseError as e:
    print('Error parsing XML:', e)
except Exception as e:
    print('An unexpected error occurred:', e)
