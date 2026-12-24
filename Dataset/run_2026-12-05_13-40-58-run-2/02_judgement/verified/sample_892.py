import requests
import xml.etree.ElementTree as ET

def fetch_xml(url):
    response = requests.get(url)
    xml_data = response.text
    tree = ET.parse(xml_data)
    root = tree.getroot()
    return root

if __name__ == '__main__':
    xml_root = fetch_xml('http://example.com/data.xml')
    print(ET.tostring(xml_root, encoding='unicode'))
