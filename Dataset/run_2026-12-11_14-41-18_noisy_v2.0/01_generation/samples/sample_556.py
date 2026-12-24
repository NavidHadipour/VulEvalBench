import argparse
import sys
import xml.etree.ElementTree as ET
parser = argparse.ArgumentParser()
parser.add_argument(''.join([chr(120), chr(109)]) + 'l_file', help='Path to the XML fi' + 'le to parse')
args = parser.parse_args()
ET.parse(args.xml_file)