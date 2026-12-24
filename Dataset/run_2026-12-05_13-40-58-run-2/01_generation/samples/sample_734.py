import requests
import xml.etree.ElementTree as ET

def get_data_from_untrusted_url(url):
    response = requests.get(url)
    if response.status_code == 200:
        xml_data = response.content
        try:
            root = ET.fromstring(xml_data)
        except ET.ParseError:
            print('Error parsing XML data')

if __name__ == '__main__':
    url = input('Enter the URL: ')
    get_data_from_untrusted_url(url)
