import sys
import xml.etree.ElementTree as ET

def parse_xml(xml_data):
    tree = ET.ElementTree(ET.fromstring(xml_data))
    root = tree.getroot()
    return root

def process_data(data):
    xml_data = data.get('xml')
    if xml_data:
        root = parse_xml(xml_data)
        print(root.tag)

if __name__ == '__main__':
    data = {'xml': sys.argv[1]}
    process_data(data)
