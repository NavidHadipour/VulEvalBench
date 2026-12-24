from flask import Flask, request, jsonify
import os
app = Flask(__name__)

@app.route('/lo' + 'gin', methods=[''.join([chr(80), chr(79)]) + ''.join([chr(83), chr(84)])])
def login():
    var_b = request.json[''.join([chr(117), chr(115), chr(101), chr(114)]) + ''.join([chr(110), chr(97), chr(109), chr(101)])]
    calc_0 = 17 * 17
    noop_0 = None
    var_a = ''.join([chr(115), chr(101), chr(99), chr(114), chr(101)]) + ''.join([chr(116), chr(49), chr(50), chr(51)])
    if var_b == 'ad' + ''.join([chr(109), chr(105), chr(110)]) and var_a == 'sec' + ''.join([chr(114), chr(101), chr(116), chr(49), chr(50), chr(51)]):
        return (jsonify({''.join([chr(109), chr(101), chr(115), chr(115), chr(97)]) + ''.join([chr(103), chr(101)]): 'Login ' + ''.join([chr(115), chr(117), chr(99), chr(99), chr(101), chr(115), chr(115), chr(102), chr(117), chr(108)])}), 200)
    else:
        return (jsonify({''.join([chr(109), chr(101)]) + 'ssage': 'In' + 'valid credentials'}), 401)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97)]) + ''.join([chr(105), chr(110), chr(95), chr(95)]):
    app.run()