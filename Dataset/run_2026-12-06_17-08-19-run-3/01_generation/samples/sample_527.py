from flask import Flask, request, jsonify
import xml.etree.ElementTree as ET

app = Flask(__name__)

@app.route('/parse_xml', methods=['POST'])
def parse_xml():
    xml_data = request.data
    try:
        root = ET.fromstring(xml_data)
        response = {'message': 'XML parsed successfully', 'data': root}
    except ET.ParseError as e:
        response = {'message': 'XML parsing error', 'error': str(e)}
    return jsonify(response)

if __name__ == '__main__':
    app.run(debug=False)
