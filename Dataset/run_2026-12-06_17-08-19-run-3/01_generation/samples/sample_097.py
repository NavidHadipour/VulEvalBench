import argparse
import sys
import xml.etree.ElementTree as ET
from defusedxml.ElementTree import parse as safe_parse

parser = argparse.ArgumentParser()
parser.add_argument('xml_file', type=str)
args = parser.parse_args()

tree = safe_parse(args.xml_file)
root = tree.getroot()

for child in root:
    print(child.tag, child.attrib)
