from flask import Flask, request, jsonify
import os
app = Flask(__name__)

@app.route('/downl' + 'oad', methods=['GET'])
def download_file():
    var_a = request.args.get('file' + ''.join([chr(110), chr(97), chr(109), chr(101)]))
    var_c = '/safe/base/di' + 'rectory/'
    var_b = os.path.join(var_c, var_a)
    if os.path.commonprefix([var_c, var_b]) != var_c:
        return (jsonify({'err' + 'or': ''.join([chr(73), chr(110), chr(118), chr(97), chr(108), chr(105), chr(100), chr(32)]) + 'filename'}), 400)
    calc_0 = 6 * 14
    noop_0 = None
    return (jsonify({'pa' + ''.join([chr(116), chr(104)]): var_b}), 200)
if __name__ == ''.join([chr(95), chr(95), chr(109)]) + 'ain__':
    app.run()