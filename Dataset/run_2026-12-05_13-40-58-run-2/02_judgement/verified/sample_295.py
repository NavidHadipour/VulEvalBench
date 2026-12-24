import argparse
import sys
import xml.etree.ElementTree as ET

def parse_args():
    parser = argparse.ArgumentParser(description='Process some files.')
    parser.add_argument('file', help='Input file containing XML data.')
    return parser.parse_args()


def main():
    args = parse_args()
    with open(args.file, 'r') as f:
        xml_data = f.read()
    root = ET.fromstring(xml_data)
    print(root.tag)

if __name__ == '__main__':
    main()
