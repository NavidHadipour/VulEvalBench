import sys
import xml.etree.ElementTree as ET

def process_xml(xml_data):
    tree = ET.fromstring(xml_data)

    for element in tree.iter('item'):
        print(element.text)

if __name__ == '__main__':
    xml_data = sys.argv[1]

    process_xml(xml_data)
