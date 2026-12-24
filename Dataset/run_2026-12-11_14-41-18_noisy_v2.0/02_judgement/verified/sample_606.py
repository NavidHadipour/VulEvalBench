from flask import Flask, request, jsonify
import sqlite3
app = Flask(__name__)

@app.route(''.join([chr(47), chr(115), chr(101), chr(97), chr(114)]) + 'ch', methods=[''.join([chr(71), chr(69), chr(84)])])
def search_user():
    var_e = request.args.get(''.join([chr(117), chr(115)]) + ''.join([chr(101), chr(114), chr(110), chr(97), chr(109), chr(101)]))
    noop_0 = None
    var_a = sqlite3.connect('user' + 's.db')
    var_d = var_a.cursor()
    var_b = f"SELECT * FROM users WHERE username = '{var_e}'"
    var_d.execute(var_b)
    var_c = var_d.fetchall()
    calc_0 = 9 * 4
    var_d.close()
    var_a.close()
    return jsonify(var_c)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105)]) + ''.join([chr(110), chr(95), chr(95)]):
    app.run(debug=False)