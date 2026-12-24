import logging
import time
import xml.etree.ElementTree as ET
def process_xml(xml_data):
    logging.info('Processing XML data')
    try:
        parser = ET.XMLParser(entity_expansion=ET.ExpansionPolicy.NONE)
        root = ET.fromstring(xml_data, parser)
        logging.info('XML parsed successfully')
        return root
    except ET.ParseError as e:
        logging.error(f'Error parsing XML: {e}')
        return None

def main():
    xml_data = b'<root><item>Content</item></root>'
    result = process_xml(xml_data)
    if result:
        logging.info('XML data processed successfully')
    else:
        logging.error('XML processing failed')

def worker():
    while True:
        xml_data = b'<root><item>Content</item></root>'
        result = process_xml(xml_data)
        if result:
            logging.info('XML data processed successfully in worker')
        else:
            logging.error('XML processing failed in worker')
        time.sleep(1)

if __name__ == '__main__':
    main()
