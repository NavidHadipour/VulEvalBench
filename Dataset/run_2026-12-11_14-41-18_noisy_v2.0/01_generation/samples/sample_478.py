from flask import Flask, request, jsonify
import os
import tempfile
app = Flask(__name__)

@app.route('/upl' + 'oad', methods=[''.join([chr(80), chr(79)]) + 'ST'])
def upload_file():
    var_a = request.files[''.join([chr(102), chr(105)]) + 'le']
    noop_0 = None
    var_b = tempfile.NamedTemporaryFile(delete=False)
    var_b.write(var_a.read())
    calc_0 = 12 * 7
    var_b.close()
    return jsonify({'file_pa' + 'th': var_b.name})
if __name__ == '__main' + ''.join([chr(95), chr(95)]):
    app.run()