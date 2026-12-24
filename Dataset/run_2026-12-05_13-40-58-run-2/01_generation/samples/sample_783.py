import argparse
import sys
import xml.etree.ElementTree as ET

def parse_xml(xml_str):
    parser = ET.XMLParser()
    parser.entity_expansion = False
    parser.dtd_validation = False
    root = ET.fromstring(xml_str)
    return root

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Parse XML from command-line')
    parser.add_argument('xml', help='XML string to parse')
    args = parser.parse_args()

    try:
        xml_root = parse_xml(args.xml)
        print('Root tag:', xml_root.tag)
    except ET.ParseError as e:
        print('Error parsing XML:', e)
    except Exception as e:
        print('An unexpected error occurred:', e)

    sys.exit(0)
