from flask import Flask, request, jsonify
import xml.etree.ElementTree as ET

app = Flask(__name__)

@app.route('/parse_xml', methods=['POST'])
def parse_xml():
    data = request.json
    xml_data = data.get('xml_data')
    if not xml_data:
        return jsonify({'error': 'XML data is required'}), 400

    try:
        from defusedxml import ElementTree as DDefusedET
        root = DDefusedET.fromstring(xml_data)
        return jsonify({'root_tag': root.tag}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
