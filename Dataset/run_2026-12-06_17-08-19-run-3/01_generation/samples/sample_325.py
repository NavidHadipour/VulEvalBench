import requests
import xml.etree.ElementTree as ET

def parse_xml(xml_data):
    root = ET.fromstring(xml_data)
    return root

def fetch_and_parse(url):
    response = requests.get(url)
    xml_data = response.content
    return parse_xml(xml_data)

if __name__ == '__main__':
    url = input('Enter XML URL: ')
    result = fetch_and_parse(url)
    print(result.tag)
