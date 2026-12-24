import argparse
import sys
import xml.etree.ElementTree as ET

def parse_xml(xml_string):
    from defusedxml import ElementTree as ET
    ET.register_namespace('', 'http://www.w3.org/1999/xhtml')
    tree = ET.fromstring(xml_string)
    root = tree.getroot()
    return root

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Parse XML with defusedxml')
    parser.add_argument('xml', type=str, help='XML string to parse')
    args = parser.parse_args()

    try:
        root = parse_xml(args.xml)
        print('XML parsed successfully')
    except ET.ParseError as e:
        print(f'Error parsing XML: {e}')
