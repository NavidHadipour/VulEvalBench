import sys
import xml.etree.ElementTree as ET

if __name__ == '__main__':
    input_xml = sys.argv[1]
    try:
        ET.parse(input_xml, ET.XMLParser(resolve_entities=False, forbid_dtd=True))
        print('XML parsed successfully.')
    except ET.ParseError as e:
        print(f'Error parsing XML: {e}')
