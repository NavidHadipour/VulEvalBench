from flask import Flask, request, jsonify
import xml.etree.ElementTree as ET

app = Flask(__name__)

@app.route('/parse_xml', methods=['POST'])
def parse_xml():
    xml_data = request.data.decode('utf-8')
    try:
        root = ET.fromstring(xml_data)
        response = {'status': 'success', 'root_tag': root.tag}
    except ET.ParseError:
        response = {'status': 'error', 'message': 'Invalid XML'}
    return jsonify(response)

if __name__ == '__main__':
    app.run(debug=True)
