import requests
import xml.etree.ElementTree as ET

def fetch_data(url):
    response = requests.get(url)
    xml_data = response.text
    ET.parse(xml_data)

if __name__ == '__main__':
    fetch_data('http://example.com/data.xml')
