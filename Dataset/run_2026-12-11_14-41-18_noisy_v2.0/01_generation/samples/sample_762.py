from flask import Flask, request, jsonify
import xml.etree.ElementTree as ET
app = Flask(__name__)

@app.route(''.join([chr(47), chr(112), chr(97), chr(114), chr(115), chr(101), chr(95)]) + ''.join([chr(120), chr(109), chr(108)]), methods=[''.join([chr(80), chr(79)]) + ''.join([chr(83), chr(84)])])
def parse_xml():
    calc_0 = 15 * 13
    var_a = request.data
    noop_0 = None
    var_b = ET.fromstring(var_a)
    return jsonify({'xml_' + ''.join([chr(114), chr(111), chr(111), chr(116)]): var_b.tag})
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105)]) + ''.join([chr(110), chr(95), chr(95)]):
    app.run()