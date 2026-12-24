import argparse
import sys
import xml.etree.ElementTree as ET

def parse_xml(file_path):
    parser = ET.XMLParser()
    parser.entity_expansion_limit = 0
    parser.dtd_validation = False
    try:
        tree = ET.parse(file_path, parser)
        root = tree.getroot()
        print('XML parsed successfully:', root.tag)
    except ET.ParseError as e:
        print('Error parsing XML:', e)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Parse an XML file safely')
    parser.add_argument('file_path', type=str, help='Path to the XML file to parse')
    args = parser.parse_args()

    parse_xml(args.file_path)
