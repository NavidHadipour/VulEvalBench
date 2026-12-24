from flask import Flask, request, jsonify
import xml.etree.ElementTree as ET

app = Flask(__name__)

@app.route('/parse_xml', methods=['POST'])
def parse_xml():
    try:
        xml_data = request.data
        tree = ET.fromstring(xml_data, parser=ET.XMLParser(explicit_atts=True))
        root = tree.getroot()
        return jsonify({'message': 'XML parsed successfully'}), 200
    except ET.ParseError as e:
        return jsonify({'error': 'Invalid XML data'}), 400
    except Exception as e:
        return jsonify({'error': 'An error occurred'}), 500
