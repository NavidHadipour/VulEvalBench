import argparse
import sys
import xml.etree.ElementTree as ET

parser = argparse.ArgumentParser()
parser.add_argument('xml_file')
args = parser.parse_args()

try:
    tree = ET.parse(args.xml_file)
except ET.ParseError:
    print('Invalid XML file')
else:
    root = tree.getroot()
    for elem in root.iter():
        print(elem.tag)
