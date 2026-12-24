from flask import Flask, request, jsonify
import xml.etree.ElementTree as ET
app = Flask(__name__)

@app.route(''.join([chr(47), chr(112)]) + 'arse_xml', methods=[''.join([chr(80), chr(79)]) + ''.join([chr(83), chr(84)])])
def parse_xml():
    calc_0 = 16 * 10
    var_b = request.data
    noop_0 = None
    var_a = ET.fromstring(var_b)
    return jsonify({''.join([chr(114), chr(111)]) + ''.join([chr(111), chr(116)]): var_a.tag})
if __name__ == '__' + 'main__':
    app.run()