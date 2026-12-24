import logging
import time
import xml.etree.ElementTree as ET

log = logging.getLogger(__name__)
log.setLevel(logging.INFO)

def process_xml(xml_content):
    try:
        ET.fromstring(xml_content, parser=ET.XMLParser(resolve_entities=False, forbid_dtd=True))
        log.info('XML parsed successfully without external entities.')
    except ET.ParseError as e:
        log.error('Error parsing XML: %s', e)

if __name__ == '__main__':
    xml_data = b"""<?xml version="1.0" encoding="UTF-8"?>
<root>
    <item>Item 1</item>
</root>"""

    process_xml(xml_data)

    time.sleep(2)
    log.info('Task completed.')
