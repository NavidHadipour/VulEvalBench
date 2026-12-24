import sys
import xml.etree.ElementTree as ET

if __name__ == '__main__':
    xml_content = '''<root>\n    <name>John Doe</name>\n    <email>john.doe@example.com</email>\n</root>'''

    try:
        root = ET.fromstring(xml_content)

        name = root.find('name').text
        email = root.find('email').text

        print(f'Name: {name}, Email: {email}')

    except ET.ParseError as e:
        print(f'Error parsing XML: {e}')

    except ET.ExternalEntityError as e:
        print(f'External entity resolution failed: {e}')

    except ET.XMLSyntaxError as e:
        print(f'Syntax error in XML: {e}')
