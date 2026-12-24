import requests
import xml.etree.ElementTree as ET

def fetch_and_parse_xml(url):
    response = requests.get(url)
    if response.status_code == 200:
        xml_data = response.text
        root = ET.fromstring(xml_data)
        print(root.tag)
    else:
        print('Failed to fetch XML data')

fetch_and_parse_xml('http://example.com/data.xml')
