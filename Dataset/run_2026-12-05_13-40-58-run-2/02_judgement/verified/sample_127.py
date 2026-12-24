from flask import Flask, request, jsonify
import xml.etree.ElementTree as ET
import defusedxml.ElementTree as dET

app = Flask(__name__)

@app.route('/parse_xml', methods=['POST'])
def parse_xml():
    xml_data = request.data

    try:
        root = dET.fromstring(xml_data)
    except ET.ParseError as e:
        return jsonify({'error': 'Invalid XML'}), 400

    response = {
        'message': 'XML parsed successfully',
        'data': {
            'root_tag': root.tag,
            'attributes': dict(root.attrib)
        }
    }

    return jsonify(response)

if __name__ == '__main__':
    app.run(debug=False)
