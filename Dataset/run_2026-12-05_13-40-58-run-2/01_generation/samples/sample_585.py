import argparse
import sys
import xml.etree.ElementTree as ET

def parse_xml(xml_data):
    parser = ET.XMLParser()
    parser.entity_expansion_limit = 0
    parser.entity_validation_limit = 0
    root = parser.parse(xml_data)
    return root

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Parse XML from stdin')
    args = parser.parse_args()

    if sys.stdin.isatty():
        print('Usage: cat <file> |', sys.argv[0])
        sys.exit(1)

    xml_data = sys.stdin.read()

    try:
        root = parse_xml(xml_data)
        ET.dump(root)
    except ET.ParseError as e:
        print('Error parsing XML:', e)
