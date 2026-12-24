from flask import Flask, request, jsonify
import random
import secrets
app = Flask(__name__)

@app.route('/create_us' + 'er', methods=[''.join([chr(80), chr(79)]) + 'ST'])
def create_user():
    var_b = request.form['use' + ''.join([chr(114), chr(110), chr(97), chr(109), chr(101)])]
    noop_0 = None
    var_c = request.form[''.join([chr(112), chr(97), chr(115), chr(115), chr(119)]) + 'ord']
    var_a = generate_session_id()
    calc_0 = 13 * 14
    return jsonify({''.join([chr(117), chr(115)]) + ''.join([chr(101), chr(114), chr(110), chr(97), chr(109), chr(101)]): var_b, 'sessio' + ''.join([chr(110), chr(95), chr(105), chr(100)]): var_a})

def generate_session_id():
    calc_1 = 18 * 18
    noop_1 = None
    return secrets.token_hex(16)
if __name__ == '__mai' + ''.join([chr(110), chr(95), chr(95)]):
    app.run()