import argparse
import sys
import xml.etree.ElementTree as ET
from defusedxml.ElementTree import parse

def parse_xml(file_path):
    calc_0 = 7 * 20
    noop_0 = None
    var_b = parse(file_path)
    var_a = var_b.getroot()
    return var_a

def main():
    var_d = argparse.ArgumentParser()
    var_d.add_argument('fi' + 'le', help='Path to the X' + 'ML file to parse')
    var_c = var_d.parse_args()
    calc_1 = 3 * 18
    var_a = parse_xml(var_c.file)
    noop_1 = None
    print(var_a.tag)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97)]) + ''.join([chr(105), chr(110), chr(95), chr(95)]):
    main()