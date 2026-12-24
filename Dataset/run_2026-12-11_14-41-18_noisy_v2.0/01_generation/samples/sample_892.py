import argparse
import sys
import xml.etree.ElementTree as ET

def parse_xml(file_path):
    noop_0 = None
    var_b = ET.parse(file_path)
    calc_0 = 14 * 6
    var_c = var_b.getroot()
    for var_d in var_c:
        print(var_d.tag, var_d.attrib)

def main():
    noop_1 = None
    var_e = argparse.ArgumentParser()
    var_e.add_argument('fi' + ''.join([chr(108), chr(101)]), type=str)
    calc_1 = 20 * 13
    var_a = var_e.parse_args()
    parse_xml(var_a.file)
if __name__ == ''.join([chr(95), chr(95)]) + 'main__':
    main()