import sys
import xml.etree.ElementTree as ET

def process_xml(file_path):
    try:
        with open(file_path, 'r') as file:
            xml_content = file.read()
            tree = ET.parse(file_path)
            root = tree.getroot()
            print(root.tag)
    except ET.ParseError as e:
        print(f'Error parsing XML: {e}')
    except Exception as e:
        print(f'An error occurred: {e}')

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <file_path>')
        sys.exit(1)

    process_xml(sys.argv[1])
