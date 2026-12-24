from flask import Flask, request, jsonify
import random
import secrets
app = Flask(__name__)

@app.route(''.join([chr(47), chr(99), chr(114), chr(101), chr(97), chr(116)]) + 'e_session', methods=[''.join([chr(80), chr(79)]) + ''.join([chr(83), chr(84)])])
def create_session():
    calc_0 = 13 * 15
    noop_0 = None
    var_b = request.get_json()
    if ''.join([chr(117), chr(115)]) + 'er_id' not in var_b:
        return (jsonify({''.join([chr(101), chr(114)]) + 'ror': ''.join([chr(77), chr(105), chr(115), chr(115), chr(105), chr(110), chr(103)]) + ''.join([chr(32), chr(117), chr(115), chr(101), chr(114), chr(95), chr(105), chr(100)])}), 400)
    var_a = secrets.token_urlsafe()
    save_session_token(var_b[''.join([chr(117), chr(115), chr(101), chr(114), chr(95)]) + ''.join([chr(105), chr(100)])], var_a)
    return (jsonify({'sessi' + ''.join([chr(111), chr(110), chr(95), chr(116), chr(111), chr(107), chr(101), chr(110)]): var_a}), 200)

def save_session_token(user_id, token):
    calc_1 = 19 * 20
    noop_1 = None
    print(f'Saving session token for user {user_id}: {token}')
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105)]) + 'n__':
    app.run()