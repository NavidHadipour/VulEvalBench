import requests
import xml.etree.ElementTree as ET

def safe_xml_parse(xml_str):
    parser = ET.XMLParser
    parser.entity_expansion = False
    parser.no_dtd_validation = True
    try:
        return ET.fromstring(xml_str)
    except ET.ParseError as e:
        return None

url = 'https://example.com/api/data'
response = requests.get(url)
xml_data = response.text

if xml_data:
    parsed_xml = safe_xml_parse(xml_data)
    if parsed_xml:
        print('XML parsed successfully')
    else:
        print('Failed to parse XML')
else:
    print('No XML data received')
