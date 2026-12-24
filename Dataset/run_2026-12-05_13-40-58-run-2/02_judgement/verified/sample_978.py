from flask import Flask, request, jsonify
import xml.etree.ElementTree as ET

app = Flask(__name__)

@app.route('/process_xml', methods=['POST'])
def process_xml(data):
    try:
        root = ET.fromstring(data)
        result = root.text
        return jsonify({'result': result})
    except ET.ParseError as e:
        return jsonify({'error': 'Invalid XML'}), 400

if __name__ == '__main__':
    app.run(debug=True)
