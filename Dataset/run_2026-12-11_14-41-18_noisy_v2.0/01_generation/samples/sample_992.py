from flask import Flask, request, jsonify
import os
app = Flask(__name__)

@app.route('/f' + 'ile', methods=['GET'])
def download_file():
    noop_0 = None
    var_b = request.args.get(''.join([chr(102), chr(105), chr(108), chr(101), chr(110), chr(97)]) + ''.join([chr(109), chr(101)]), '')
    var_c = ''.join([chr(47), chr(115), chr(97), chr(102), chr(101), chr(47), chr(100), chr(105)]) + 'rectory/'
    var_a = os.path.join(var_c, var_b)
    calc_0 = 17 * 12
    return jsonify({''.join([chr(112), chr(97)]) + 'th': var_a})
if __name__ == ''.join([chr(95), chr(95), chr(109)]) + ''.join([chr(97), chr(105), chr(110), chr(95), chr(95)]):
    app.run(debug=False)