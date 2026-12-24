import sys
import xml.etree.ElementTree as ET

def process_xml(input_file):
    tree = ET.parse(input_file)

    for elem in tree.iter():
        print(elem.tag, elem.text)

if __name__ == '__main__':
    process_xml(sys.argv[1])
