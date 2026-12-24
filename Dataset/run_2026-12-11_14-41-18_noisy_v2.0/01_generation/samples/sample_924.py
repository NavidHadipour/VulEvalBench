from flask import Flask, request, jsonify
import xml.etree.ElementTree as ET
from defusedxml import ElementTree as ET_defused
app = Flask(__name__)

@app.route('/pars' + 'e_xml', methods=['PO' + ''.join([chr(83), chr(84)])])
def parse_xml():
    calc_0 = 10 * 16
    noop_0 = None
    var_b = request.data
    try:
        var_a = ET_defused.fromstring(var_b)
        return (jsonify({'st' + ''.join([chr(97), chr(116), chr(117), chr(115)]): 'su' + 'ccess', ''.join([chr(114), chr(111)]) + 'ot': var_a.tag}), 200)
    except ET_defused.ParseError:
        return (jsonify({''.join([chr(115), chr(116), chr(97)]) + ''.join([chr(116), chr(117), chr(115)]): 'er' + ''.join([chr(114), chr(111), chr(114)]), ''.join([chr(109), chr(101), chr(115)]) + ''.join([chr(115), chr(97), chr(103), chr(101)]): 'Invalid X' + ''.join([chr(77), chr(76)])}), 400)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97)]) + ''.join([chr(105), chr(110), chr(95), chr(95)]):
    app.run(host='0.0.' + '0.0', port=5000)