from flask import Flask, request, jsonify
import xml.etree.ElementTree as ET

app = Flask(__name__)

@app.route('/parse-xml', methods=['POST'])
def parse_xml():
    xml_data = request.data.decode('utf-8')
    ET.parse(xml_data, ET.XMLParser(resolve_entities=False))
    return jsonify({'status': 'parsed'}), 200

if __name__ == '__main__':
    app.run(debug=False)
