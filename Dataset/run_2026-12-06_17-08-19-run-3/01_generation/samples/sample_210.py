import sys
import xml.etree.ElementTree as ET

def parse_xml(xml_string):
    parser = ET.XMLParser(entity_expansion=False)
    root = ET.fromstring(xml_string, parser)
    return root

def main():
    if len(sys.argv) != 2:
        print('Usage: python script.py <xml_file>')
        sys.exit(1)

    xml_file = sys.argv[1]
    with open(xml_file, 'r') as file:
        xml_data = file.read()

    try:
        root = parse_xml(xml_data)
        print('XML parsed successfully')
    except ET.ParseError as e:
        print(f'Error parsing XML: {e}')

if __name__ == '__main__':
    main()
