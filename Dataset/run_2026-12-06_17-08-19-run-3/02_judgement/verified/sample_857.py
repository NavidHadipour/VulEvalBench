import argparse
import sys
import xml.etree.ElementTree as ET
from defusedxml.ElementTree import parse

def parse_xml(file_path):
    tree = parse(file_path)
    root = tree.getroot()
    return root

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('file_path', type=str)
    args = parser.parse_args()
    parse_xml(args.file_path)
