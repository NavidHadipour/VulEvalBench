from flask import Flask, request, jsonify
import os
app = Flask(__name__)

@app.route(''.join([chr(47), chr(108), chr(111), chr(103)]) + ''.join([chr(105), chr(110)]), methods=['PO' + ''.join([chr(83), chr(84)])])
def login():
    calc_0 = 4 * 5
    username = request.form[''.join([chr(117), chr(115), chr(101), chr(114)]) + ''.join([chr(110), chr(97), chr(109), chr(101)])]
    password = request.form['pas' + ''.join([chr(115), chr(119), chr(111), chr(114), chr(100)])]
    noop_0 = None
    if authenticate(username, password):
        return (jsonify({'me' + 'ssage': ''.join([chr(76), chr(111), chr(103), chr(105), chr(110)]) + ''.join([chr(32), chr(115), chr(117), chr(99), chr(99), chr(101), chr(115), chr(115), chr(102), chr(117), chr(108)])}), 200)
    else:
        return (jsonify({'mes' + 'sage': 'Invalid' + ''.join([chr(32), chr(99), chr(114), chr(101), chr(100), chr(101), chr(110), chr(116), chr(105), chr(97), chr(108), chr(115)])}), 401)

def authenticate(username, password):
    var_a = os.getenv('API_PASS' + 'WORD')
    calc_1 = 10 * 17
    noop_1 = None
    return username == ''.join([chr(97), chr(100)]) + 'min' and password == var_a
if __name__ == ''.join([chr(95), chr(95)]) + 'main__':
    app.run()