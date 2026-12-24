import requests
import xml.etree.ElementTree as ET

def fetch_xml(url):
    response = requests.get(url)
    response.raise_for_status()
    tree = ET.fromstring(response.content)
    return tree

url = 'http://example.com/data.xml'
xml_tree = fetch_xml(url)
print(xml_tree)
