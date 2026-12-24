from flask import Flask, request, jsonify
import xml.etree.ElementTree as ET
from defusedxml.ElementTree import parse

app = Flask(__name__)

@app.route('/parse_xml', methods=['POST'])
def parse_xml():
    xml_data = request.data
    try:
        tree = parse(xml_data)
        root = tree.getroot()
        return jsonify({'message': 'XML parsed successfully', 'root': root.tag}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
