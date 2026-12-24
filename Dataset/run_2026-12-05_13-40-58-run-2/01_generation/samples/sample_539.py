import requests
import xml.etree.ElementTree as ET

def fetch_xml(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
        xml_data = response.text
        root = ET.fromstring(xml_data)
        return root
    except requests.exceptions.RequestException as e:
        print(f'Error fetching XML: {e}')
        return None

if __name__ == '__main__':
    url = 'http://example.com/data.xml'
    fetch_xml(url)
