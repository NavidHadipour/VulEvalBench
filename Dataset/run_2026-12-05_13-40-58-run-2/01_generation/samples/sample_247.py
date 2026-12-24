import requests
import xml.etree.ElementTree as ET

def fetch_xml(url):
    response = requests.get(url)
    if response.status_code == 200:
        return response.text
    else:
        return None

def parse_xml(xml_content):
    parser = ET.XMLParser(dtd_validation=False, resolve_entities=False)

    try:
        root = ET.fromstring(xml_content, parser)
        return root
    except ET.ParseError as e:
        print(f'Error parsing XML: {e}')
        return None

if __name__ == '__main__':
    url = 'http://example.com/data.xml'
    xml_content = fetch_xml(url)

    if xml_content:
        root = parse_xml(xml_content)
        if root:
            pass
    else:
        print('Failed to fetch XML content')
