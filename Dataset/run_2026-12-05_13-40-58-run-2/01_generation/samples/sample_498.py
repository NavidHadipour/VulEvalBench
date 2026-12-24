import sys
import xml.etree.ElementTree as ET

if __name__ == '__main__':
    try:
        xml_data = ET.fromstring(sys.argv[1])
    except ET.ParseError:
        print('Invalid XML')
