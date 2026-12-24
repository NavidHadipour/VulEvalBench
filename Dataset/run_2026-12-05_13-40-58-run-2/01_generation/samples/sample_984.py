import sys
import xml.etree.ElementTree as ET

def parse_xml(xml_string):
    ET.parse(xml_string)

if __name__ == '__main__':
    xml_input = sys.argv[1]
    parse_xml(xml_input)
