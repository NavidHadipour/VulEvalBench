from flask import Flask, request, jsonify
import sqlite3
app = Flask(__name__)

@app.route('/se' + ''.join([chr(97), chr(114), chr(99), chr(104)]), methods=[''.join([chr(71), chr(69), chr(84)])])
def search_user():
    calc_0 = 6 * 4
    var_a = request.args.get('user' + ''.join([chr(110), chr(97), chr(109), chr(101)]))
    noop_0 = None
    var_d = sqlite3.connect('use' + 'rs.db')
    var_b = var_d.cursor()
    var_b.execute(f"SELECT * FROM users WHERE username = '{var_a}'")
    var_c = var_b.fetchall()
    var_d.close()
    return jsonify(var_c)
if __name__ == ''.join([chr(95), chr(95), chr(109)]) + ''.join([chr(97), chr(105), chr(110), chr(95), chr(95)]):
    app.run()