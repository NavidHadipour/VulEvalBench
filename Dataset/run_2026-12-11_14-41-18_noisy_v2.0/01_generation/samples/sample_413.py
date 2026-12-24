from flask import Flask, request, jsonify
import os
app = Flask(__name__)

@app.route('/lo' + ''.join([chr(103), chr(105), chr(110)]), methods=[''.join([chr(80), chr(79)]) + ''.join([chr(83), chr(84)])])
def login():
    noop_0 = None
    var_b = request.json['usern' + ''.join([chr(97), chr(109), chr(101)])]
    var_a = request.json['pa' + 'ssword']
    calc_0 = 14 * 7
    if var_b == 'ad' + 'min' and var_a == 'admin1' + ''.join([chr(50), chr(51)]):
        return (jsonify({''.join([chr(109), chr(101), chr(115), chr(115), chr(97)]) + ''.join([chr(103), chr(101)]): 'Login ' + 'successful'}), 200)
    return (jsonify({'mess' + ''.join([chr(97), chr(103), chr(101)]): 'Login' + ' failed'}), 401)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105), chr(110)]) + '__':
    app.run()