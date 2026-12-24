import argparse
import sys
import xml.etree.ElementTree as ET

def parse_xml(xml_file):
    parser = ET.XMLParser(resolve_entities=False, forbid_dtd=True)
    tree = ET.parse(xml_file, parser)
    root = tree.getroot()
    for child in root:
        print(child.tag, child.text)


def main(args):
    parser = argparse.ArgumentParser(description='Parse an XML file safely from an untrusted source.')
    parser.add_argument('xml_file', type=str, help='Path to the XML file to parse.')
    args = parser.parse_args()
    parse_xml(args.xml_file)

if __name__ == '__main__':
    main(sys.argv[1:])
