import sys
import xml.etree.ElementTree as ET

if __name__ == '__main__':
    xml_data = sys.stdin.read()

    from defusedxml import ElementTree

    try:
        root = ElementTree.fromstring(xml_data)

        for child in root:
            print(child.tag, child.text)

    except ET.ParseError as e:
        print('Error parsing XML:', e)
