from flask import Flask, request, jsonify
import xml.etree.ElementTree as ET

app = Flask(__name__)

@app.route('/parse_xml', methods=['POST'])
def parse_xml():
    xml_data = request.data
    try:
        parser = ET.XMLParser(entity_expansion=False)
        root = ET.fromstring(xml_data, parser=parser)
        return jsonify({'root_tag': root.tag})
    except ET.ParseError as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=False)
