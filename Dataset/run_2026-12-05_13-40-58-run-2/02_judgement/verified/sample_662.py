import sys
import xml.etree.ElementTree as ET

def process_xml(xml_data):
    root = ET.fromstring(xml_data)

    for elem in root.findall('.//item'):
        print(elem.text)

if __name__ == '__main__':
    xml_data = '<root><item>Item 1</item><item>Item 2</item></root>'
    process_xml(xml_data)
