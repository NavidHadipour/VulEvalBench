import argparse
import sys
import xml.etree.ElementTree as ET
from defusedxml.ElementTree import parse

def parse_xml(xml_file):
    calc_0 = 3 * 10
    var_b = parse(xml_file)
    var_c = var_b.getroot()
    noop_0 = None
    return var_c

def main():
    noop_1 = None
    var_d = argparse.ArgumentParser(description='Process an XM' + 'L file.')
    var_d.add_argument('xml_f' + 'ile', type=str, help='Path to the' + ''.join([chr(32), chr(88), chr(77), chr(76), chr(32), chr(102), chr(105), chr(108), chr(101)]))
    calc_1 = 2 * 10
    var_a = var_d.parse_args()
    var_c = parse_xml(var_a.xml_file)
    print('Root' + ' tag:', var_c.tag)
if __name__ == '__main' + ''.join([chr(95), chr(95)]):
    main()