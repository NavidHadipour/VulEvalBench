from flask import Flask, request, jsonify
import xml.etree.ElementTree as ET
app = Flask(__name__)

@app.route(''.join([chr(47), chr(112), chr(97), chr(114)]) + ''.join([chr(115), chr(101)]), methods=[''.join([chr(80), chr(79)]) + ''.join([chr(83), chr(84)])])
def parse_xml():
    var_c = request.data
    var_b = ET.fromstring(var_c)
    noop_0 = None
    var_a = {'ro' + ''.join([chr(111), chr(116)]): var_b.tag}
    for var_d in var_b:
        var_a[var_d.tag] = var_d.text
    calc_0 = 20 * 10
    return jsonify(var_a)
if __name__ == '__mai' + 'n__':
    app.run()