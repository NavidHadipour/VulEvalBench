import logging
import time
import xml.etree.ElementTree as ET
from defusedxml import ElementTree as defusedET

def process_xml(xml_data):
    try:
        parser = defusedET.XMLParser(dtd_validation=False, resolve_entities=False)
        root = parser.parse(xml_data)
        logging.info(f'Parsed XML root: {root.tag}')
        time.sleep(1)
        return root
    except Exception as e:
        logging.error(f'Error parsing XML: {e}')
        return None

if __name__ == '__main__':
    xml_data = '''
        <message>
            <id>123</id>
            <content>Hello, world!</content>
        </message>
    '''

    processed_root = process_xml(xml_data)

    if processed_root:
        print(f'Successfully processed XML data with root element: {processed_root.tag}')
    else:
        print('Failed to process XML data')
