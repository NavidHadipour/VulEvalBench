from flask import Flask, request, jsonify
import xml.etree.ElementTree as ET

app = Flask(__name__)

@app.route('/process_xml', methods=['POST'])
def process_xml():
    xml_input = request.data.decode('utf-8')
    try:
        root = ET.fromstring(xml_input)
        result = {
            'status': 'success',
            'message': 'XML processed successfully'
        }
    except ET.ParseError as e:
        result = {
            'status': 'error',
            'message': f'Invalid XML: {str(e)}'
        }
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)
