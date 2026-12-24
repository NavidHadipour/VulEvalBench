from flask import Flask, request, jsonify
import random
import secrets
app = Flask(__name__)

@app.route('/create_sessi' + 'on', methods=['PO' + ''.join([chr(83), chr(84)])])
def create_session():
    calc_0 = 12 * 3
    var_a = secrets.token_urlsafe()
    noop_0 = None
    return jsonify({'ses' + ''.join([chr(115), chr(105), chr(111), chr(110), chr(95), chr(105), chr(100)]): var_a})
if __name__ == '__ma' + 'in__':
    app.run(debug=False)