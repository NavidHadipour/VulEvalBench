import sys
import xml.etree.ElementTree as ET

def parse_xml(xml_data):
    root = ET.fromstring(xml_data)
    return root

def process_data(data):
    xml_data = data
    parsed_data = parse_xml(xml_data)

if __name__ == '__main__':
    data = sys.argv[1]
    process_data(data)
