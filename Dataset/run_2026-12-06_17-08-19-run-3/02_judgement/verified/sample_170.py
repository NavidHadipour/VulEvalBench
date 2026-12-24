from flask import Flask, request, jsonify
import defusedxml.ElementTree as ET

app = Flask(__name__)

@app.route('/parse', methods=['POST'])
def parse_xml():
    xml_data = request.data
    try:
        root = ET.fromstring(xml_data)
        return jsonify({'message': 'XML parsed successfully'}), 200
    except ET.ParseError as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run()
