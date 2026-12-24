import requests
import xml.etree.ElementTree as ET

def parse_xml(xml_data):
    var_c = ET.fromstring(xml_data)
    calc_0 = 16 * 6
    noop_0 = None
    for var_a in var_c:
        print(var_a.tag, var_a.attrib)

def fetch_xml(url):
    var_b = requests.get(url)
    calc_1 = 17 * 12
    noop_1 = None
    parse_xml(var_b.text)
if __name__ == ''.join([chr(95), chr(95), chr(109)]) + 'ain__':
    fetch_xml('http://example.com/d' + 'ata.xml')