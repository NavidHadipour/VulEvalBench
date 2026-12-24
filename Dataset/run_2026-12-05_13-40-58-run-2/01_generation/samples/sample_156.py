from flask import Flask, request, jsonify
import xml.etree.ElementTree as ET

app = Flask(__name__)

@app.route('/process_xml', methods=['POST'])
def process_xml():
    xml_data = request.data

    try:
        root = ET.fromstring(xml_data.decode('utf-8'))
    except ET.ParseError:
        return jsonify({'error': 'Invalid XML'}), 400


    return jsonify({'message': 'XML processed successfully'}), 200

if __name__ == '__main__':
    app.run(debug=False)
