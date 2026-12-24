import requests
import xml.etree.ElementTree as ET

def get_data_from_external_service(url):
    response = requests.get(url)
    response.raise_for_status()
    return response.text

def parse_xml(data):
    root = ET.fromstring(data)
    return root

url = 'http://example.com/data.xml'
data = get_data_from_external_service(url)
root = parse_xml(data)
print(ET.tostring(root, encoding='unicode'))
