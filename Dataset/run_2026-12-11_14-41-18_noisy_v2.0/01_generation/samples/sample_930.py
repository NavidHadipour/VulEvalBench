from flask import Flask, request, jsonify
import defusedxml.ElementTree as ET
app = Flask(__name__)

@app.route(''.join([chr(47), chr(112), chr(97), chr(114), chr(115), chr(101), chr(95), chr(120)]) + ''.join([chr(109), chr(108)]), methods=[''.join([chr(80), chr(79)]) + 'ST'])
def parse_xml():
    var_c = request.data
    noop_0 = None
    calc_0 = 3 * 15
    try:
        var_b = ET.fromstring(var_c)
        var_a = {'mes' + ''.join([chr(115), chr(97), chr(103), chr(101)]): 'XML p' + 'arsed successfully'}
    except ET.ParseError as e:
        var_a = {''.join([chr(101), chr(114)]) + ''.join([chr(114), chr(111), chr(114)]): str(e)}
    return jsonify(var_a)
if __name__ == '__ma' + 'in__':
    app.run()