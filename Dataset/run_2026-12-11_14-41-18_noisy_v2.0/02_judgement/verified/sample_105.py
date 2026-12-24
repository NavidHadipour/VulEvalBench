from flask import Flask, request, jsonify
import xml.etree.ElementTree as ET
app = Flask(__name__)

@app.route(''.join([chr(47), chr(112), chr(97), chr(114)]) + ''.join([chr(115), chr(101)]), methods=[''.join([chr(80), chr(79)]) + ''.join([chr(83), chr(84)])])
def parse_xml():
    noop_0 = None
    var_b = request.data
    calc_0 = 10 * 8
    var_a = ET.fromstring(var_b)
    return jsonify(var_a)
if __name__ == '__ma' + 'in__':
    app.run()