import requests
import xml.etree.ElementTree as ET

def fetch_data_from_untrusted_source(url):
    response = requests.get(url)
    response.raise_for_status()
    return response.text

def parse_xml_with_defusedxml(xml_data):
    try:
        parser = ET.XMLParser(dtd_validation=False, resolve_entities=False)
        root = ET.fromstring(xml_data, parser)
        return root
    except ET.ParseError as e:
        print(f'Error parsing XML: {e}')
        return None

if __name__ == '__main__':
    url = 'http://example.com/data.xml'
    xml_data = fetch_data_from_untrusted_source(url)
    if xml_data:
        root = parse_xml_with_defusedxml(xml_data)
        if root:
            for child in root:
                print(child.tag, child.text)
