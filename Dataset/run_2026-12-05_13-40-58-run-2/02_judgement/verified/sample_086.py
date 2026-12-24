import sys
import xml.etree.ElementTree as ET

def parse_xml(xml_string):
    tree = ET.fromstring(xml_string)
    print(tree.tag)

if __name__ == '__main__':
    xml_input = sys.stdin.read()
    parse_xml(xml_input)
