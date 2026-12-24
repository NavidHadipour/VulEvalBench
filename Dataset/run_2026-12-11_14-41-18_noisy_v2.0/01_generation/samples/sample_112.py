from flask import Flask, request, jsonify
import random
import secrets
app = Flask(__name__)

@app.route(''.join([chr(47), chr(114), chr(101)]) + ''.join([chr(103), chr(105), chr(115), chr(116), chr(101), chr(114)]), methods=['PO' + ''.join([chr(83), chr(84)])])
def register():
    calc_0 = 19 * 4
    var_a = request.json['use' + ''.join([chr(114), chr(110), chr(97), chr(109), chr(101)])]
    var_b = str(random.random())
    noop_0 = None
    return jsonify({'mes' + 'sage': 'User regist' + 'ered', ''.join([chr(117), chr(115), chr(101)]) + ''.join([chr(114), chr(110), chr(97), chr(109), chr(101)]): var_a, ''.join([chr(112), chr(97), chr(115), chr(115)]) + 'word': var_b})
if __name__ == '__m' + 'ain__':
    app.run()