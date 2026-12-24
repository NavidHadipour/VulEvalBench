import requests
import xml.etree.ElementTree as ET

def parse_xml(xml_data):
    root = ET.fromstring(xml_data)
    return root.tag

def get_data_from_url(url):
    response = requests.get(url)
    xml_data = response.text
    return parse_xml(xml_data)

if __name__ == '__main__':
    url = input('Enter URL: ')
    result = get_data_from_url(url)
    print(result)
