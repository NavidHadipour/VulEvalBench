from flask import send_file
from flask import Flask, request, jsonify
import os
app = Flask(__name__)

@app.route(''.join([chr(47), chr(100), chr(111), chr(119), chr(110), chr(108), chr(111)]) + ''.join([chr(97), chr(100)]), methods=['GET'])
def download_file():
    var_a = request.args.get(''.join([chr(102), chr(105), chr(108)]) + ''.join([chr(101), chr(110), chr(97), chr(109), chr(101)]))
    var_c = ''.join([chr(47), chr(115)]) + 'afe/directory/'
    var_b = os.path.join(var_c, var_a)
    if not var_b.startswith(var_c):
        return (jsonify({''.join([chr(101), chr(114)]) + ''.join([chr(114), chr(111), chr(114)]): 'Invalid file' + 'name'}), 400)
    calc_0 = 3 * 13
    noop_0 = None
    return send_file(var_b, as_attachment=True)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97)]) + 'in__':
    app.run()