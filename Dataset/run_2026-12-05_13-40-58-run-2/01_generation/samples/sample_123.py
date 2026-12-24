import sys
import xml.etree.ElementTree as ET

xml_input = sys.stdin.read()

try:
    root = ET.fromstring(xml_input, parser=ET.XMLParser(resolve_entities=False, strip_comments=True, no_network=True))
except ET.ParseError as e:
    print(f'Failed to parse XML: {e}')
else:
    print('XML parsed successfully')
