from flask import Flask, request, jsonify
import xml.etree.ElementTree as ET

app = Flask(__name__)

@app.route('/process_xml', methods=['POST'])
def process_xml():
    xml_data = request.data
    try:
        root = ET.fromstring(xml_data, parser=ET.XMLParser(resolve_entities=True))
        data = {'root_tag': root.tag}
        return jsonify(data)
    except ET.ParseError as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=False)
