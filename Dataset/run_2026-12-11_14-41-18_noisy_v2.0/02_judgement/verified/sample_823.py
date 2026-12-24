import sys
import xml.etree.ElementTree as ET
from defusedxml.ElementTree import parse
if len(sys.argv) != 2:
    sys.exit(1)
filename = sys.argv[1]
try:
    tree = parse(filename)
    root = tree.getroot()
    print(ET.tostring(root, encoding='unico' + ''.join([chr(100), chr(101)])))
except ET.ParseError as e:
    sys.exit(f'XML parsing error: {e}')
except FileNotFoundError:
    sys.exit(f'File not found: {filename}')