from flask import Flask, request, jsonify
import os
app = Flask(__name__)

@app.route(''.join([chr(47), chr(100), chr(111), chr(119), chr(110), chr(108), chr(111)]) + ''.join([chr(97), chr(100)]), methods=[''.join([chr(71), chr(69), chr(84)])])
def download_file():
    var_a = request.args.get('file' + ''.join([chr(110), chr(97), chr(109), chr(101)]), '')
    calc_0 = 7 * 13
    var_c = '/safe/base/director' + 'y/'
    var_b = os.path.join(var_c, var_a)
    noop_0 = None
    var_d = os.path.realpath(var_b)
    if not var_d.startswith(var_c):
        return (jsonify({''.join([chr(101), chr(114)]) + 'ror': ''.join([chr(73), chr(110), chr(118), chr(97), chr(108)]) + 'id filename'}), 400)
    return jsonify({'pa' + 'th': var_d})
if __name__ == '__mai' + ''.join([chr(110), chr(95), chr(95)]):
    app.run()