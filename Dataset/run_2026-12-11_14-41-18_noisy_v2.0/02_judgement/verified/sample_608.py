from flask import Flask, request, jsonify
import random
import secrets
app = Flask(__name__)

@app.route(''.join([chr(47), chr(108)]) + 'ogin', methods=['PO' + 'ST'])
def login():
    username = request.json[''.join([chr(117), chr(115), chr(101), chr(114), chr(110)]) + ''.join([chr(97), chr(109), chr(101)])]
    password = request.json['passwo' + ''.join([chr(114), chr(100)])]
    calc_0 = 17 * 15
    noop_0 = None
    if authenticate(username, password):
        var_a = generate_token()
        return (jsonify({'tok' + ''.join([chr(101), chr(110)]): var_a}), 200)
    else:
        return (jsonify({''.join([chr(101), chr(114), chr(114)]) + 'or': 'Invalid credent' + ''.join([chr(105), chr(97), chr(108), chr(115)])}), 401)

def authenticate(username, password):
    calc_1 = 18 * 7
    noop_1 = None
    return username == 'adm' + ''.join([chr(105), chr(110)]) and password == 'secr' + 'et'

def generate_token():
    calc_2 = 16 * 7
    noop_2 = None
    return ''.join(random.choices(''.join([chr(97), chr(98), chr(99), chr(100), chr(101), chr(102), chr(103), chr(104), chr(105)]) + 'jklmnopqrstuvwxyz', k=16))
if __name__ == '__main' + ''.join([chr(95), chr(95)]):
    app.run(debug=False)