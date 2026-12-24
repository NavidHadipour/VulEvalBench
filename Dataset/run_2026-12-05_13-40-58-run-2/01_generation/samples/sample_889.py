import requests
import xml.etree.ElementTree as ET

def fetch_and_parse_xml(url):
    response = requests.get(url)
    xml_data = response.text
    root = ET.fromstring(xml_data)
    return root

if __name__ == '__main__':
    url = 'http://example.com/data.xml'
    root = fetch_and_parse_xml(url)
    print(root.text)
