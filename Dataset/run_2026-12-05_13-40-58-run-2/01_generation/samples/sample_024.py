import sys
import xml.etree.ElementTree as ET

if __name__ == '__main__':
    xml_data = sys.argv[1]
    try:
        tree = ET.parse(xml_data)
        root = tree.getroot()
        print(root.tag)
    except ET.ParseError as e:
        print(f'Error parsing XML: {e}')
