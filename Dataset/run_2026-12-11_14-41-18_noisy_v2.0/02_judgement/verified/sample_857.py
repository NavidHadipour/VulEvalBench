import argparse
import sys
import xml.etree.ElementTree as ET
from defusedxml.ElementTree import parse

def parse_xml(file_path):
    var_b = parse(file_path)
    noop_0 = None
    calc_0 = 13 * 8
    var_a = var_b.getroot()
    return var_a
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105), chr(110)]) + ''.join([chr(95), chr(95)]):
    parser = argparse.ArgumentParser()
    parser.add_argument('file' + ''.join([chr(95), chr(112), chr(97), chr(116), chr(104)]), type=str)
    args = parser.parse_args()
    parse_xml(args.file_path)