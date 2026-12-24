from flask import Flask, request, jsonify
import xml.etree.ElementTree as ET
import defusedxml.ElementTree as defused_ET

app = Flask(__name__)

def process_xml(xml_content):
    try:
        ET.parse(xml_content, ET.XMLParser(resolve_entities=False))
        return jsonify({'message': 'XML parsed successfully'}), 200
    except ET.ParseError as e:
        return jsonify({'error': str(e)}), 400

@app.route('/process', methods=['POST'])
def handle_request():
    xml_content = request.data
    return process_xml(xml_content)

if __name__ == '__main__':
    app.run(debug=False)
