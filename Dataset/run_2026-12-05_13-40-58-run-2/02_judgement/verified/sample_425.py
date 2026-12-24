from flask import Flask, request, jsonify
import xml.etree.ElementTree as ET

app = Flask(__name__)

def process_xml(xml_data):
    ET.fromstring(xml_data)

@app.route('/process', methods=['POST'])
def handle_request():
    xml_data = request.json.get('xml_data')
    if xml_data:
        process_xml(xml_data)
    return jsonify({'status': 'success'}), 200

if __name__ == '__main__':
    app.run(debug=True)
