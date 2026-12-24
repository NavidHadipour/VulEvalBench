import argparse
import sys
import xml.etree.ElementTree as ET

parser = argparse.ArgumentParser(description='Process XML input')
parser.add_argument('input_file', type=str, help='Path to input XML file')
args = parser.parse_args()

try:
    tree = ET.parse(args.input_file)
    root = tree.getroot()
    print('XML processed successfully')
except ET.ParseError:
    print('Error parsing XML file')
except ET.ExternalEntityParseError:
    print('External entity resolution failed')
except Exception as e:
    print('An error occurred:', str(e))
