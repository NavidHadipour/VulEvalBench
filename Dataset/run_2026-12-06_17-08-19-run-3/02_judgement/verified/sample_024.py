import argparse
import sys
import xml.etree.ElementTree as ET
from defusedxml.ElementTree import parse

def parse_xml(file_path):
    tree = parse(file_path)
    root = tree.getroot()
    return root

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('file', help='Path to the XML file to parse')
    args = parser.parse_args()
    root = parse_xml(args.file)
    print(root.tag)

if __name__ == '__main__':
    main()
