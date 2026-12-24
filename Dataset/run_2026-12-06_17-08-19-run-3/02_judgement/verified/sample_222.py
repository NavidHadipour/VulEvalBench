import sys
import xml.etree.ElementTree as ET

xml_data = sys.argv[1]
root = ET.fromstring(xml_data)
print(root.tag)
