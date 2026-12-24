from flask import Flask, request, jsonify
import xml.etree.ElementTree as ET
import defusedxml.ElementTree as defusedxml

app = Flask(__name__)

@app.route('/parse_xml', methods=['POST'])
def parse_xml():
    xml_data = request.data
    try:
        root = defusedxml.ElementTree.fromstring(xml_data)
        data = {'info': root.find('info').text}
        return jsonify(data)
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=False)
