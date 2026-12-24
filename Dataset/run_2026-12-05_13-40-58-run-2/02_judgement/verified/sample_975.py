from flask import Flask, request, jsonify
import xml.etree.ElementTree as ET

app = Flask(__name__)

@app.route('/parse_xml', methods=['POST'])
def parse_xml():
    xml_data = request.data
    try:
        root = ET.fromstring(xml_data)
        return jsonify({'status': 'success', 'message': 'XML parsed successfully'}), 200
    except ET.ParseError as e:
        return jsonify({'status': 'error', 'message': 'Invalid XML'}), 400

if __name__ == '__main__':
    app.run(debug=False)
