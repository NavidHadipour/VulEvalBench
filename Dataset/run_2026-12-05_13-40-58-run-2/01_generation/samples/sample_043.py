from flask import Flask, request, jsonify
import xml.etree.ElementTree as ET

app = Flask(__name__)

@app.route('/process_xml', methods=['POST'])
def process_xml():
    xml_input = request.get_data(as_text=True)

    root = ET.fromstring(xml_input, parser=ET.XMLParser(resolve_entities=True))

    data = {
        'root_tag': root.tag,
        'child_tag': root.find('child').text if root.find('child') is not None else 'No child'
    }

    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=False)
