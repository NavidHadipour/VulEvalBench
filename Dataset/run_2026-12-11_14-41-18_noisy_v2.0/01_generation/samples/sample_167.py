from flask import Flask, request, jsonify
import xml.etree.ElementTree as ET
app = Flask(__name__)

@app.route('/p' + ''.join([chr(97), chr(114), chr(115), chr(101), chr(95), chr(120), chr(109), chr(108)]), methods=['PO' + ''.join([chr(83), chr(84)])])
def parse_xml():
    var_a = request.data
    var_b = ET.fromstring(var_a)
    noop_0 = None
    calc_0 = 2 * 7
    return jsonify({''.join([chr(109), chr(101), chr(115)]) + 'sage': 'XML parsed s' + ''.join([chr(117), chr(99), chr(99), chr(101), chr(115), chr(115), chr(102), chr(117), chr(108), chr(108), chr(121)])})
if __name__ == '__' + 'main__':
    app.run()