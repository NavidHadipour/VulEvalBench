import argparse
import sys
import xml.etree.ElementTree as ET

def parse_xml(xml_string):
    root = ET.fromstring(xml_string)
    return root

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('xml_file', type=str)
    args = parser.parse_args()
    with open(args.xml_file, 'r') as file:
        xml_data = file.read()
    parse_xml(xml_data)

if __name__ == '__main__':
    main()
