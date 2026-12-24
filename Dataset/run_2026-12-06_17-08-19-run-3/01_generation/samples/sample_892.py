import argparse
import sys
import xml.etree.ElementTree as ET

def parse_xml(file_path):
    tree = ET.parse(file_path)
    root = tree.getroot()
    for child in root:
        print(child.tag, child.attrib)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('file', type=str)
    args = parser.parse_args()
    parse_xml(args.file)

if __name__ == '__main__':
    main()
