import argparse
import sys
import xml.etree.ElementTree as ET

parser = argparse.ArgumentParser(description='Process an XML file and parse its elements')
parser.add_argument('file', help='Path to the XML file to process')
args = parser.parse_args()

def parse_xml(file):
    parser = ET.XMLParser(dtd_validation=False, resolve_entities=False)
    tree = ET.parse(file, parser)
    return tree.getroot()

if __name__ == '__main__':
    root = parse_xml(args.file)
    print(root.tag)
