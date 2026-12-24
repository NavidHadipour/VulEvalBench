import requests
import xml.etree.ElementTree as ET
from defusedxml import defusedxml

def fetch_and_parse_xml(url):
    response = requests.get(url)
    response.raise_for_status()
    xml_data = response.text
    parsed_xml = defusedxml.ElementTree.fromstring(xml_data)
    return parsed_xml

if __name__ == '__main__':
    url = 'http://example.com/data.xml'
    xml_tree = fetch_and_parse_xml(url)
    print(ET.tostring(xml_tree, encoding='unicode'))
