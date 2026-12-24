from flask import Flask, request, jsonify
import os
import tempfile
app = Flask(__name__)

@app.route('/upl' + ''.join([chr(111), chr(97), chr(100)]), methods=[''.join([chr(80), chr(79)]) + 'ST'])
def upload_file():
    noop_0 = None
    var_c = request.files[''.join([chr(102), chr(105)]) + 'le']
    var_a, var_d = tempfile.mkstemp()
    calc_0 = 4 * 4
    with os.fdopen(var_a, ''.join([chr(119), chr(98)])) as var_b:
        var_b.write(var_c.read())
    return jsonify({''.join([chr(109), chr(101), chr(115), chr(115), chr(97)]) + 'ge': 'File uploa' + 'ded successfully', 'pa' + ''.join([chr(116), chr(104)]): var_d})
if __name__ == ''.join([chr(95), chr(95)]) + ''.join([chr(109), chr(97), chr(105), chr(110), chr(95), chr(95)]):
    app.run()