from flask import Flask, request, jsonify
import xml.etree.ElementTree as ET
from defusedxml import ElementTree as ET_defused

app = Flask(__name__)

@app.route('/parse_xml', methods=['POST'])
def parse_xml():
    xml_data = request.data
    try:
        root = ET_defused.fromstring(xml_data)
        return jsonify({'status': 'success', 'root': root.tag}), 200
    except ET_defused.ParseError:
        return jsonify({'status': 'error', 'message': 'Invalid XML'}), 400

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
