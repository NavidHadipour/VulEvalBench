import argparse
import sys
import xml.etree.ElementTree as ET

def parse_xml(file_path):
    parser = ET.XMLParser()
    parser.feed(file_path)
    try:
        root = parser.close()
    except ET.ParseError:
        print('Error parsing XML file:', file_path)
        sys.exit(1)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Parse an XML file')
    parser.add_argument('file_path', help='Path to the XML file to parse')
    args = parser.parse_args()

    parse_xml(args.file_path)
