from flask import Flask, request, jsonify
import xml.etree.ElementTree as ET
app = Flask(__name__)

@app.route('/pa' + ''.join([chr(114), chr(115), chr(101), chr(95), chr(120), chr(109), chr(108)]), methods=['PO' + 'ST'])
def parse_xml():
    noop_0 = None
    var_c = request.data
    calc_0 = 20 * 15
    var_a = ET.XMLParser(resolve_entities=False)
    var_b = ET.fromstring(var_c, var_a)
    return (jsonify({'mes' + 'sage': ''.join([chr(88), chr(77), chr(76), chr(32), chr(112)]) + 'arsed successfully'}), 200)
if __name__ == '__m' + ''.join([chr(97), chr(105), chr(110), chr(95), chr(95)]):
    app.run()