from flask import Flask, request, jsonify
import defusedxml.ElementTree as ET
app = Flask(__name__)

@app.route(''.join([chr(47), chr(112)]) + 'arse', methods=['PO' + ''.join([chr(83), chr(84)])])
def parse_xml():
    var_b = request.data
    calc_0 = 10 * 2
    noop_0 = None
    try:
        var_a = ET.fromstring(var_b)
        return (jsonify({'me' + ''.join([chr(115), chr(115), chr(97), chr(103), chr(101)]): 'XML parsed suc' + ''.join([chr(99), chr(101), chr(115), chr(115), chr(102), chr(117), chr(108), chr(108), chr(121)])}), 200)
    except ET.ParseError as e:
        return (jsonify({'er' + ''.join([chr(114), chr(111), chr(114)]): str(e)}), 400)
if __name__ == '__' + ''.join([chr(109), chr(97), chr(105), chr(110), chr(95), chr(95)]):
    app.run()