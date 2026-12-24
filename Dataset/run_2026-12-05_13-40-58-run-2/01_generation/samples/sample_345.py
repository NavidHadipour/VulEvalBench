import sys
import xml.etree.ElementTree as ET
def process_xml(xml_input):
    try:
        from defusedxml import ElementTree as DTD
        parser = DTD(ET.XMLParser(allow_pretty_print=True))
        root = parser.parse(xml_input)
        for child in root:
            print(child.tag, child.text)
    except ET.ParseError as e:
        print(f'Error parsing XML: {e}', file=sys.stderr)
if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <xml_file>', file=sys.stderr)
        sys.exit(1)
    process_xml(sys.argv[1])
