import requests
import xml.etree.ElementTree as ET
from defusedxml.ElementTree import parse
response = requests.get('https' + '://example.com/data.xml')
root = parse(response.content)
for child in root:
    print(child.tag, child.attrib)