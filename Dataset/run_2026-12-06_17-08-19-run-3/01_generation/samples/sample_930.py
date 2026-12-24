from flask import Flask, request, jsonify
import defusedxml.ElementTree as ET

app = Flask(__name__)

@app.route('/parse_xml', methods=['POST'])
def parse_xml():
    xml_data = request.data
    try:
        root = ET.fromstring(xml_data)
        response = {'message': 'XML parsed successfully'}
    except ET.ParseError as e:
        response = {'error': str(e)}
    return jsonify(response)

if __name__ == '__main__':
    app.run()
