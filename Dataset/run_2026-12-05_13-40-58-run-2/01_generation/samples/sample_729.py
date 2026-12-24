from flask import Flask, request, jsonify
import xml.etree.ElementTree as ET

app = Flask(__name__)

@app.route('/process_xml', methods=['POST'])
def process_xml():
    data = request.get_json()
    xml_string = data.get('xml_string')

    try:
        ET.parse(xml_string)
        return jsonify({'status': 'success', 'message': 'XML processed successfully'}), 200
    except ET.ParseError as e:
        return jsonify({'status': 'error', 'message': 'XML parsing error: ' + str(e)}), 400

if __name__ == '__main__':
    app.run(debug=False)
