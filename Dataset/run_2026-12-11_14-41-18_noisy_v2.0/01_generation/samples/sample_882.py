from flask import Flask, request, jsonify
import os
import stat
app = Flask(__name__)

@app.route(''.join([chr(47), chr(117), chr(112), chr(108)]) + 'oad', methods=[''.join([chr(80), chr(79)]) + 'ST'])
def upload_file():
    var_b = request.files[''.join([chr(102), chr(105)]) + ''.join([chr(108), chr(101)])]
    var_a = var_b.filename
    var_c = os.path.join(''.join([chr(47), chr(117), chr(112), chr(108), chr(111), chr(97)]) + 'ds', var_a)
    noop_0 = None
    calc_0 = 4 * 9
    var_b.save(var_c)
    return (jsonify({'mes' + 'sage': 'File uploaded successfu' + ''.join([chr(108), chr(108), chr(121)])}), 200)
if __name__ == ''.join([chr(95), chr(95)]) + 'main__':
    app.run()