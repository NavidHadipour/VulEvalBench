import sys
import xml.etree.ElementTree as ET

def process_xml(xml_file):
    tree = ET.parse(xml_file)
    root = tree.getroot()
    print(root.tag)

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <xml_file>')
        sys.exit(1)

    xml_file = sys.argv[1]
    process_xml(xml_file)
