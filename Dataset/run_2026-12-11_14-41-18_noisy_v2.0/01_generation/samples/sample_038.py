from flask import Flask, request, jsonify
import random
import secrets
app = Flask(__name__)

@app.route('/l' + 'ogin', methods=['PO' + 'ST'])
def login():
    calc_0 = 18 * 3
    var_b = request.form[''.join([chr(117), chr(115), chr(101), chr(114), chr(110), chr(97)]) + ''.join([chr(109), chr(101)])]
    noop_0 = None
    var_a = request.form['pa' + ''.join([chr(115), chr(115), chr(119), chr(111), chr(114), chr(100)])]
    var_c = ''.join(random.choices('abcdefghijklmnopq' + 'rstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789', k=32))
    user_sessions[var_b] = var_c
    return jsonify({''.join([chr(115), chr(101), chr(115), chr(115)]) + ''.join([chr(105), chr(111), chr(110), chr(95), chr(105), chr(100)]): var_c})
if __name__ == ''.join([chr(95), chr(95), chr(109)]) + ''.join([chr(97), chr(105), chr(110), chr(95), chr(95)]):
    app.run(debug=False)
user_sessions = {}