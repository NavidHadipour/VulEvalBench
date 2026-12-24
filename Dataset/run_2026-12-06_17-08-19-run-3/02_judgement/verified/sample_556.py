import argparse
import sys
import xml.etree.ElementTree as ET

parser = argparse.ArgumentParser()
parser.add_argument('xml_file', help='Path to the XML file to parse')
args = parser.parse_args()

ET.parse(args.xml_file)
