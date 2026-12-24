import requests
import xml.etree.ElementTree as ET

def parse_xml(xml_data):
    root = ET.fromstring(xml_data)
    for child in root:
        print(child.tag, child.attrib)

def fetch_xml(url):
    response = requests.get(url)
    parse_xml(response.text)

if __name__ == '__main__':
    fetch_xml('http://example.com/data.xml')
