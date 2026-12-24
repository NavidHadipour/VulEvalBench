import requests
import xml.etree.ElementTree as ET

def fetch_and_parse_xml(url):
    response = requests.get(url)
    response.raise_for_status()
    xml_data = response.text
    root = ET.fromstring(xml_data)
    return root

if __name__ == '__main__':
    url = 'https://example.com/api/data'
    root = fetch_and_parse_xml(url)
    print('XML parsed successfully:', root.tag)
