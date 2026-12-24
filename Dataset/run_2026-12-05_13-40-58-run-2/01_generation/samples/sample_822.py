import logging
import time
import xml.etree.ElementTree as ET

logging.basicConfig(level=logging.INFO)

def process_xml(xml_data):
    try:
        root = ET.fromstring(xml_data)
        logging.info(f'XML parsed successfully: {root.tag}')
    except ET.ParseError as e:
        logging.error(f'XML parsing error: {e}')

if __name__ == '__main__':
    xml_data = '<root><item>Example</item></root>'
    process_xml(xml_data)

    time.sleep(1)
    logging.info('Background task completed.')
