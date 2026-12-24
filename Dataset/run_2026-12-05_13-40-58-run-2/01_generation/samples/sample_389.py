import logging
import time
import xml.etree.ElementTree as ET

logger = logging.getLogger(__name__)

def process_xml(xml_data):
    try:
        root = ET.fromstring(xml_data)

        for child in root:
            logger.info(f'Processing {child.tag}: {child.text}')

    except ET.ParseError:
        logger.error('Failed to parse XML data, potential XXE attack. Skipping processing.')

if __name__ == '__main__':
    xml_data = b'<root><child>text</child></root>'
    process_xml(xml_data)
