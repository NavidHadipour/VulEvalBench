import logging
import time
import xml.etree.ElementTree as ET

def process_xml(xml_data):
    logging.debug(f'Processing XML: {xml_data}')
    try:
        tree = ET.fromstring(xml_data)
        logging.debug('XML parsed successfully')
        return tree
    except ET.ParseError as e:
        logging.error(f'Failed to parse XML: {e}')
        return None
