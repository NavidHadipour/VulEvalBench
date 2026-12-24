from flask import Flask, request, jsonify
import xml.etree.ElementTree as ET

app = Flask(__name__)

@app.route('/parse_xml', methods=['POST'])
def parse_xml():
    xml_data = request.data
    root = ET.fromstring(xml_data)
    return jsonify({'message': 'XML parsed successfully'})

if __name__ == '__main__':
    app.run()
