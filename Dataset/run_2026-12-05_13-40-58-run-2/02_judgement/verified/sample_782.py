import logging
import time
import xml.etree.ElementTree as ET

def process_xml(xml_input):
    parser = ET.XMLParser(resolve_entities=False, strip_cdata=False)

    try:
        root = ET.fromstring(xml_input, parser=parser)

        for child in root:
            print(f'Element: {child.tag}, Text: {child.text}')

    except ET.ParseError as e:
        logging.error(f'Failed to parse XML: {e}')

if __name__ == '__main__':
    xml_data = "<root><item>Item 1</item><item>Item 2</item></root>"
    process_xml(xml_data)
