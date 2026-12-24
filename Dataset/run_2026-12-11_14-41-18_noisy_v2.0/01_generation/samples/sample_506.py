from flask import Flask, request, jsonify
import secrets
app = Flask(__name__)

@app.route(''.join([chr(47), chr(99), chr(114), chr(101), chr(97), chr(116), chr(101), chr(95), chr(115), chr(101), chr(115)]) + 'sion', methods=[''.join([chr(80), chr(79)]) + 'ST'])
def create_session():
    calc_0 = 3 * 8
    var_a = request.json
    noop_0 = None
    var_b = secrets.token_hex(16)
    return (jsonify({''.join([chr(115), chr(101), chr(115), chr(115)]) + 'ion_token': var_b}), 200)
if __name__ == '__main' + '__':
    app.run()