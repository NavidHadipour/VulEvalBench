from flask import Flask, request, jsonify
import xml.etree.ElementTree as ET

app = Flask(__name__)

@app.route('/process_xml', methods=['POST'])
def process_xml():
    xml_data = request.data
    try:
        ET.parse(xml_data)
        return jsonify({'message': 'XML processed successfully'}), 200
    except ET.ParseError as e:
        return jsonify({'error': 'Invalid XML format'}), 400

if __name__ == '__main__':
    app.run(debug=True)
