import requests
import xml.etree.ElementTree as ET

def safe_parse_xml(xml_data):
    try:
        parser = ET.XMLParser(resolve_entities=False, forbid_dtd=True)
        root = ET.fromstring(xml_data, parser=parser)
        return root
    except ET.ParseError as e:
        print(f'Error parsing XML: {e}')
        return None

url = 'https://api.example.com/data'
response = requests.get(url)
xml_data = response.text
root = safe_parse_xml(xml_data)
if root:
    print('XML parsed successfully')
else:
    print('Failed to parse XML')
