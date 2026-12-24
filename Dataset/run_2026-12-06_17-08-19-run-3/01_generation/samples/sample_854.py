import requests
import xml.etree.ElementTree as ET
from defusedxml import ElementTree as DefusedET

def fetch_and_parse_xml(url):
    response = requests.get(url)
    xml_data = response.content
    root = DefusedET.fromstring(xml_data)
    return root

if __name__ == '__main__':
    url = 'https://example.com/data.xml'
    data = fetch_and_parse_xml(url)
    print(data.tag)
