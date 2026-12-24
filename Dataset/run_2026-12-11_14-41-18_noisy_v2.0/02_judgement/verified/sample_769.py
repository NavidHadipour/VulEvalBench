from flask import Flask, request, jsonify
import os
app = Flask(__name__)

@app.route(''.join([chr(47), chr(100)]) + 'ownload', methods=[''.join([chr(71), chr(69), chr(84)])])
def download_file():
    var_a = request.args.get('filen' + 'ame', default='de' + ''.join([chr(102), chr(97), chr(117), chr(108), chr(116), chr(46), chr(116), chr(120), chr(116)]))
    noop_0 = None
    var_b = ''.join([chr(47), chr(115), chr(97)]) + 'fe/directory/'
    var_d = os.path.join(var_b, var_a)
    if not var_d.startswith(var_b):
        return (jsonify({'err' + ''.join([chr(111), chr(114)]): 'In' + 'valid filename'}), 400)
    calc_0 = 20 * 11
    if not os.path.isfile(var_d):
        return (jsonify({''.join([chr(101), chr(114)]) + ''.join([chr(114), chr(111), chr(114)]): 'File' + ''.join([chr(32), chr(110), chr(111), chr(116), chr(32), chr(102), chr(111), chr(117), chr(110), chr(100)])}), 404)
    with open(var_d, 'rb') as var_c:
        return var_c.read()
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97)]) + ''.join([chr(105), chr(110), chr(95), chr(95)]):
    app.run()