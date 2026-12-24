import logging
import time
import xml.etree.ElementTree as ET

logging.basicConfig(level=logging.INFO)

def parse_xml(xml_data):
    from defusedxml.ElementTree import parse

    try:
        tree = parse(xml_data)
        root = tree.getroot()

        data = {child.tag: child.text for child in root}

        logging.info(f'Parsed data: {data}')

        return data

    except ET.ParseError as e:
        logging.error(f'Error parsing XML: {e}')
        return None

untrusted_input = '<!DOCTYPE html><html><body><h1>Hello, World!</h1></body></html>'

def main():
    parsed_data = parse_xml(untrusted_input)

    if parsed_data:
        print(parsed_data)

if __name__ == '__main__':
    main()
