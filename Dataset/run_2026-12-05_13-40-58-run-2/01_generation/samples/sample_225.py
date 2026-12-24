import argparse
import sys
import xml.etree.ElementTree as ET
import defusedxml.ElementTree as DE

def parse_xml(xml_string):
    parser = DE.XMLParser(disallow_doctype=True, resolve_entities=False)
    return DE.fromstring(xml_string)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Parse an XML string safely')
    parser.add_argument('xml_string', type=str, help='XML string to parse')
    args = parser.parse_args()

    try:
        root = parse_xml(args.xml_string)
        print('Parsed XML:', root)
    except DE.ParseError as e:
        print('Error parsing XML:', e)
        sys.exit(1)

    sys.exit(0)
