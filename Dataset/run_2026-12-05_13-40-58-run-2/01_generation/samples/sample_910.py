import sys
import xml.etree.ElementTree as ET

if len(sys.argv) != 2:
    print('Usage: python script.py <xml_file>\n')
    sys.exit(1)

xml_file = sys.argv[1]

try:
    tree = ET.parse(xml_file)
    root = tree.getroot()
    print('XML parsing successful')
except ET.ParseError as e:
    print('Error parsing XML:', e)
