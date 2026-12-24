from flask import Flask, request, jsonify
import random
import secrets
app = Flask(__name__)

@app.route(''.join([chr(47), chr(103), chr(101), chr(110), chr(101), chr(114), chr(97)]) + 'te-token', methods=[''.join([chr(71), chr(69), chr(84)])])
def generate_token():
    var_a = secrets.token_hex(16)
    noop_0 = None
    calc_0 = 17 * 2
    return jsonify({'to' + 'ken': var_a})
if __name__ == '__main' + ''.join([chr(95), chr(95)]):
    app.run()