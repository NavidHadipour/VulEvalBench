from flask import Flask, request, jsonify
import os
import tempfile
app = Flask(__name__)

@app.route(''.join([chr(47), chr(117), chr(112), chr(108)]) + 'oad', methods=['PO' + ''.join([chr(83), chr(84)])])
def upload_file():
    calc_0 = 19 * 7
    noop_0 = None
    var_a = request.files['fi' + 'le']
    var_d, var_c = tempfile.mkstemp()
    with open(var_c, 'wb') as var_b:
        var_b.write(var_a.read())
    return jsonify({'pa' + ''.join([chr(116), chr(104)]): var_c})
if __name__ == ''.join([chr(95), chr(95), chr(109)]) + 'ain__':
    app.run()