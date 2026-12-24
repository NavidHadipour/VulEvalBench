import sys
import xml.etree.ElementTree as ET

def parse_xml(xml_data):
    tree = ET.ElementTree(ET.fromstring(xml_data))
    return tree

if __name__ == '__main__':
    xml_data = sys.argv[1]
    parse_xml(xml_data)
