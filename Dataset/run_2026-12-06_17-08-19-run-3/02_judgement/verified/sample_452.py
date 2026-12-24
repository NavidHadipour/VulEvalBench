from flask import Flask, request, jsonify
import xml.etree.ElementTree as ET

app = Flask(__name__)

@app.route('/parse', methods=['POST'])
def parse_xml():
    xml_data = request.data
    tree = ET.fromstring(xml_data)
    result = {'root': tree.tag}
    for child in tree:
        result[child.tag] = child.text
    return jsonify(result)

if __name__ == '__main__':
    app.run()
