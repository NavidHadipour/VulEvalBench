from flask import Flask, request, jsonify
import xml.etree.ElementTree as ET
from defusedxml import ElementTree as ET

app = Flask(__name__)

@app.route('/parse_xml', methods=['POST'])
def parse_xml():
    try:
        xml_data = request.json.get('xml_data', '')
        parser = ET.XMLParser(resolve_entities=False, forbid_dtd=True)
        root = ET.fromstring(xml_data, parser)
        response = {'status': 'success', 'root': root.tag}
    except ET.ParseError:
        response = {'status': 'error', 'message': 'Invalid XML data'}
    return jsonify(response)

if __name__ == '__main__':
    app.run(debug=False)
