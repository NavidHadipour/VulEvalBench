import requests
import xml.etree.ElementTree as ET

def fetch_and_parse_xml(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
        xml_data = response.text
        root = ET.fromstring(xml_data, parser=ET.XMLParser(entity_expansion=False))
        return root
    except requests.exceptions.RequestException as e:
        print(f'Error fetching or parsing XML: {e}')
        return None

if __name__ == '__main__':
    url = 'https://example.com/untrusted-data.xml'
    root = fetch_and_parse_xml(url)
    if root is not None:
        pass
