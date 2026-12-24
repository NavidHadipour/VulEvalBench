import argparse
import sys
import xml.etree.ElementTree as ET

def parse_xml(xml_data):
    parser = ET.XMLParser(resolve_entities=False, forbid_dtd=True)
    try:
        ET.fromstring(xml_data, parser)
        print('XML parsed successfully')
    except ET.ParseError:
        print('XML parsing failed')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Parse XML data')
    parser.add_argument('xml_data', type=str, help='XML data to parse')
    args = parser.parse_args()

    parse_xml(args.xml_data)
