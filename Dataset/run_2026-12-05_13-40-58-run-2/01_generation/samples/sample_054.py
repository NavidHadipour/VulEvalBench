from flask import Flask, request, jsonify
import xml.etree.ElementTree as ET
from defusedxml import ElementTree as DefusedElementTree

app = Flask(__name__)

@app.route('/parse', methods=['POST'])
def parse_xml(request):
    xml_data = request.data

    try:
        tree = DefusedElementTree.fromstring(xml_data)

        root = tree.getroot()
        result = {
            'root_tag': root.tag,
            'child_tags': [child.tag for child in root]
        }

        return jsonify(result)

    except ET.ParseError as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=False)
