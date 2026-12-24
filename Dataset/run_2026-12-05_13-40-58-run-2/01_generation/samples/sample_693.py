import requests
import xml.etree.ElementTree as ET

def fetch_xml(url):
    response = requests.get(url)
    if response.status_code == 200:
        xml_content = response.text
        root = ET.fromstring(xml_content)
        return root
    else:
        return None

def process_xml(xml_root):
    for element in xml_root.iter():
        print(element.tag, element.text)

if __name__ == '__main__':
    url = input('Enter the URL: ')
    xml_root = fetch_xml(url)
    if xml_root is not None:
        process_xml(xml_root)
