import sys
import xml.etree.ElementTree as ET
from defusedxml.ElementTree import parse as defused_parse
if len(sys.argv) != 2:
    sys.exit('Usage: python script.py <xm' + 'l_file>')
xml_file = sys.argv[1]
try:
    tree = defused_parse(xml_file)
    root = tree.getroot()
    print(f'Root tag: {root.tag}')
except ET.ParseError as e:
    print(f'XML parsing error: {e}')