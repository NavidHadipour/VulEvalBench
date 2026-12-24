import logging
import time
import xml.etree.ElementTree as ET

LOG = logging.getLogger(__name__)
LOG.setLevel(logging.INFO)

def fetch_and_parse_xml(xml_data):
    try:
        parser = ET.XMLParser(resolve_entities=False, strip_cdata=True)
        root = ET.fromstring(xml_data, parser)
        LOG.info('Parsed XML root element: %s', root.tag)
        return root
    except ET.ParseError as e:
        LOG.error('Failed to parse XML: %s', e)
        return None

if __name__ == '__main__':
    xml_data = '<root><child>Text</child></root>'
    root = fetch_and_parse_xml(xml_data)
    if root is not None:
        for child in root:
            LOG.info('Child tag: %s', child.tag)

LOG.info('Program execution completed.')
