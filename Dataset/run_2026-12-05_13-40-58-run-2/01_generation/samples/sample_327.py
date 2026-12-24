import logging
import time
import xml.etree.ElementTree as ET

logging.basicConfig(level=logging.INFO)

def process_message(message):
    try:
        root = ET.fromstring(message)
        logging.info('XML parsed successfully: %s', root.tag)
    except ET.ParseError as e:
        logging.error('Failed to parse XML: %s', e)

if __name__ == '__main__':
    for i in range(5):
        message = f"<root><child>{i}</child></root>"
        process_message(message)
        time.sleep(1)

    raise Exception('Simulated crash for testing purposes')
