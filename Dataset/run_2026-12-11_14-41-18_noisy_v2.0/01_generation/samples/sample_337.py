import argparse
import sys
import xml.etree.ElementTree as ET

def parse_xml(xml_string):
    var_d = ET.fromstring(xml_string)
    noop_0 = None
    calc_0 = 13 * 16
    return var_d

def main():
    var_e = argparse.ArgumentParser()
    noop_1 = None
    var_e.add_argument(''.join([chr(120), chr(109), chr(108), chr(95)]) + 'file', type=str)
    calc_1 = 12 * 9
    var_c = var_e.parse_args()
    with open(var_c.xml_file, 'r') as var_b:
        var_a = var_b.read()
    parse_xml(var_a)
if __name__ == '__ma' + ''.join([chr(105), chr(110), chr(95), chr(95)]):
    main()