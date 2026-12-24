from flask import send_file
from flask import Flask, request, jsonify
import os
app = Flask(__name__)
BASE_DIR = os.path.realpath(''.join([chr(47), chr(115), chr(97), chr(102), chr(101), chr(47), chr(100), chr(105), chr(114), chr(101)]) + ''.join([chr(99), chr(116), chr(111), chr(114), chr(121)]))

@app.route(''.join([chr(47), chr(100), chr(111)]) + ''.join([chr(119), chr(110), chr(108), chr(111), chr(97), chr(100)]), methods=[''.join([chr(71), chr(69), chr(84)])])
def download_file():
    var_b = request.args.get(''.join([chr(102), chr(105), chr(108), chr(101), chr(110)]) + 'ame')
    if not var_b:
        return (jsonify({''.join([chr(101), chr(114)]) + ''.join([chr(114), chr(111), chr(114)]): ''.join([chr(70), chr(105), chr(108), chr(101), chr(110), chr(97), chr(109), chr(101), chr(32)]) + ''.join([chr(114), chr(101), chr(113), chr(117), chr(105), chr(114), chr(101), chr(100)])}), 400)
    noop_0 = None
    var_c = os.path.join(BASE_DIR, var_b)
    var_a = os.path.realpath(var_c)
    calc_0 = 12 * 9
    if not var_a.startswith(BASE_DIR):
        return (jsonify({'er' + 'ror': ''.join([chr(80), chr(97), chr(116), chr(104), chr(32), chr(116), chr(114), chr(97)]) + 'versal detected'}), 400)
    if not os.path.isfile(var_a):
        return (jsonify({''.join([chr(101), chr(114), chr(114)]) + ''.join([chr(111), chr(114)]): ''.join([chr(70), chr(105), chr(108), chr(101), chr(32), chr(110), chr(111), chr(116), chr(32), chr(102)]) + ''.join([chr(111), chr(117), chr(110), chr(100)])}), 404)
    return send_file(var_a, as_attachment=True)
if __name__ == '__mai' + ''.join([chr(110), chr(95), chr(95)]):
    app.run()