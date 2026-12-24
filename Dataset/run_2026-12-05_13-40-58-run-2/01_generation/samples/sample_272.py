from flask import Flask, request, jsonify
import xml.etree.ElementTree as ET

app = Flask(__name__)

@app.route('/parse_xml', methods=['POST'])
def parse_xml():
    data = request.json
    try:
        root = ET.fromstring(data['xml'])
        return jsonify({'result': 'XML parsed successfully'})
    except ET.ParseError as e:
        return jsonify({'error': 'XML parsing error: ' + str(e)})

if __name__ == '__main__':
    app.run(debug=True)
