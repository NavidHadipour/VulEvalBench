from flask import Flask, request, jsonify
import xml.etree.ElementTree as ET

app = Flask(__name__)

@app.route('/parse', methods=['POST'])
def parse_xml():
    xml_data = request.get_data()
    tree = ET.fromstring(xml_data)
    return jsonify({'parsed': tree.text})

if __name__ == '__main__':
    app.run(debug=False)
