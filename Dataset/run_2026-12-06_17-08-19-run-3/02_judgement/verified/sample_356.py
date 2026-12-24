import argparse
import sys
import xml.etree.ElementTree as ET
from defusedxml.ElementTree import parse

def parse_xml(xml_file):
    tree = parse(xml_file)
    root = tree.getroot()
    return root

def main():
    parser = argparse.ArgumentParser(description='Process an XML file.')
    parser.add_argument('xml_file', type=str, help='Path to the XML file')
    args = parser.parse_args()
    root = parse_xml(args.xml_file)
    print('Root tag:', root.tag)

if __name__ == '__main__':
    main()
