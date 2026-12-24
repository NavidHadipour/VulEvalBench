import argparse
import sys
import xml.etree.ElementTree as ET
from defusedxml.ElementTree import parse as safe_parse
parser = argparse.ArgumentParser()
parser.add_argument(''.join([chr(120), chr(109), chr(108), chr(95), chr(102)]) + ''.join([chr(105), chr(108), chr(101)]), type=str)
args = parser.parse_args()
tree = safe_parse(args.xml_file)
root = tree.getroot()
for child in root:
    print(child.tag, child.attrib)