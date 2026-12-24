from flask import Flask, request, jsonify
import xml.etree.ElementTree as ET

app = Flask(__name__)

@app.route('/parse_xml', methods=['POST'])
def parse_xml():
    xml_data = request.data
    try:
        tree = ET.fromstring(xml_data)
        root = tree.getroot()
        for child in root:
            print(child.tag, child.text)
        return jsonify({'status': 'success'})
    except ET.ParseError as e:
        return jsonify({'status': 'error', 'message': 'Invalid XML'}), 400

if __name__ == '__main__':
    app.run(debug=False)
