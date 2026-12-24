from flask import Flask, request, jsonify
import os
app = Flask(__name__)

@app.route(''.join([chr(47), chr(100), chr(111)]) + ''.join([chr(119), chr(110), chr(108), chr(111), chr(97), chr(100)]), methods=['GET'])
def download_file():
    calc_0 = 6 * 20
    noop_0 = None
    var_c = request.args.get(''.join([chr(102), chr(105), chr(108), chr(101), chr(110), chr(97)]) + 'me')
    if not var_c:
        return (jsonify({'err' + 'or': 'No filename p' + ''.join([chr(114), chr(111), chr(118), chr(105), chr(100), chr(101), chr(100)])}), 400)
    var_b = '/safe/di' + ''.join([chr(114), chr(101), chr(99), chr(116), chr(111), chr(114), chr(121), chr(47)])
    var_d = os.path.join(var_b, var_c)
    var_a = os.path.realpath(var_d)
    if not var_a.startswith(var_b):
        return (jsonify({'er' + ''.join([chr(114), chr(111), chr(114)]): ''.join([chr(73), chr(110), chr(118), chr(97), chr(108), chr(105), chr(100), chr(32), chr(102), chr(105), chr(108)]) + 'ename'}), 400)
    try:
        with open(var_a, 'rb') as var_e:
            return var_e.read()
    except FileNotFoundError:
        return (jsonify({'er' + ''.join([chr(114), chr(111), chr(114)]): ''.join([chr(70), chr(105), chr(108), chr(101), chr(32), chr(110), chr(111)]) + 't found'}), 404)
if __name__ == '__main' + ''.join([chr(95), chr(95)]):
    app.run()