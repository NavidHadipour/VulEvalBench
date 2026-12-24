import sys
import xml.etree.ElementTree as ET

def parse_xml(xml_data):
    root = ET.fromstring(xml_data)
    print(root.tag)

if __name__ == '__main__':
    xml_input = sys.argv[1]
    parse_xml(xml_input)
