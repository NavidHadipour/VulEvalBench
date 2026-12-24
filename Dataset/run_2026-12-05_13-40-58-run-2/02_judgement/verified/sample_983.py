import sys
import xml.etree.ElementTree as ET

def process_xml(xml_string):
    parser = ET.XMLParser(resolve_entities=False, forbid_dtd=True)

    try:
        root = ET.fromstring(xml_string, parser=parser)

        for child in root:
            print(child.tag, child.text)

    except ET.ParseError as e:
        print(f"Error parsing XML: {e}")

if __name__ == "__main__":
    xml_data = "<?xml version='1.0' encoding='UTF-8'?><root><child>value</child></root>"

    process_xml(xml_data)
