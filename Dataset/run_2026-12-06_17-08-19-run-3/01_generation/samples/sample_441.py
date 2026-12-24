from flask import Flask, request, jsonify
import xml.etree.ElementTree as ET
from defusedxml.ElementTree import parse

app = Flask(__name__)

@app.route('/xml', methods=['POST'])
def parse_xml():
    xml_data = request.data
    tree = parse(ET.fromstring(xml_data), forbid_dtd=True)
    return jsonify(tree)

if __name__ == '__main__':
    app.run()
