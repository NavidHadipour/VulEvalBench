import sys
import xml.etree.ElementTree as ET
def process_xml(xml_data):
    try:
        parser = ET.XMLParser(resolve_entities=False, forbid_dtd=True)
        root = ET.fromstring(xml_data, parser=parser)
        print(f'Root element: {root.tag}')
    except ET.ParseError as e:
        print(f'Error parsing XML: {e}')
sys.exit(0)
