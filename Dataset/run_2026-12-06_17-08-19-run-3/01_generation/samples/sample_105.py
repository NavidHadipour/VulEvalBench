from flask import Flask, request, jsonify
import xml.etree.ElementTree as ET

app = Flask(__name__)

@app.route('/parse', methods=['POST'])
def parse_xml():
    data = request.data
    tree = ET.fromstring(data)
    return jsonify(tree)

if __name__ == '__main__':
    app.run()
