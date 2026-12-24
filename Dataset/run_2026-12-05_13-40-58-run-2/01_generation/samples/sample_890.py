import requests
import xml.etree.ElementTree as ET

def fetch_xml(url):
    response = requests.get(url)
    response.raise_for_status()
    xml_content = response.text

    from defusedxml.etree import ElementTree
    tree = ElementTree.fromstring(xml_content)
    root = tree.getroot()

    data = {
        child.tag: child.text for child in root
    }

    return data

url = 'https://example.com/api/data'
data = fetch_xml(url)
print(data)
