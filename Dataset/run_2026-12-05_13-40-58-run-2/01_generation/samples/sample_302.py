from flask import Flask, request, jsonify
import xml.etree.ElementTree as ET
def parse_xml(xml_data):
    parser = ET.XMLParser(entity_resolvers=None)
    root = ET.fromstring(xml_data, parser=parser)
    return ET.tostring(root, encoding='unicode')

app = Flask(__name__)

@app.route('/process_xml', methods=['POST'])
def process_xml():
    xml_data = request.data
    if not xml_data:
        return jsonify({'error': 'No XML data provided'}), 400

    parsed_xml = parse_xml(xml_data)
    return jsonify({'parsed_xml': parsed_xml})

if __name__ == '__main__':
    app.run(debug=False)
