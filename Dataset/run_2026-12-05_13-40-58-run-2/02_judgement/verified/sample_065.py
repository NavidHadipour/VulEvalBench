import requests
import xml.etree.ElementTree as ET
def fetch_data(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
        xml_data = response.text
        parser = ET.XMLParser(resolve_entities=False, DTD_validation=False)
        root = ET.fromstring(xml_data, parser)
        print(ET.tostring(root, encoding='unicode'))
    except requests.exceptions.RequestException as e:
        print(f'Error fetching data: {e}')

if __name__ == '__main__':
    url = 'https://example.com/api/data'
    fetch_data(url)
