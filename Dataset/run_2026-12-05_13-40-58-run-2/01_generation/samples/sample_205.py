import logging
import time
import xml.etree.ElementTree as ET

def process_xml(xml_data):
    logging.info(f'Received XML: {xml_data}')

    try:
        parsed_xml = ET.fromstring(xml_data, ET.XMLParser(entity_expansion=True))
        logging.info('XML parsed successfully')
        process_content(parsed_xml)
    except ET.ParseError as e:
        logging.error(f'Failed to parse XML: {e}')


def process_content(root):
    logging.info('Processing XML content')

if __name__ == '__main__':
    xml_data = """<root>\n    <child>value1</child>\n    <child>value2</child>\n</root>"""
    process_xml(xml_data)

    time.sleep(5)

logging.shutdown()
