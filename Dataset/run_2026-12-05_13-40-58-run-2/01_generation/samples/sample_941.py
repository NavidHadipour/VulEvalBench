import requests
import xml.etree.ElementTree as ET

def fetch_and_parse_xml(url):
    response = requests.get(url)
    response.raise_for_status()
    xml_data = response.text
    tree = ET.fromstring(xml_data)
    return tree

if __name__ == '__main__':
    url = 'http://example.com/data.xml'
    tree = fetch_and_parse_xml(url)
    for elem in tree.iter():
        print(elem.tag, elem.text)
