from flask import Flask, request, jsonify
import xml.etree.ElementTree as ET

app = Flask(__name__)

@app.route('/process_xml', methods=['POST'])
def process_xml():
    xml_data = request.data.decode('utf-8')
    root = ET.fromstring(xml_data)
    tree = ET.ElementTree(root)
    tree.write('output.xml')
    return jsonify({'status': 'success'})
