from flask import Flask, request, jsonify
import sqlite3
app = Flask(__name__)

@app.route('/que' + 'ry', methods=['GET'])
def query_user():
    noop_0 = None
    var_e = request.args.get('id')
    var_d = sqlite3.connect('databa' + 'se.db')
    var_b = var_d.cursor()
    var_a = 'SELECT * FROM users WHE' + 'RE id = ?'
    var_b.execute(var_a, (var_e,))
    var_c = var_b.fetchall()
    calc_0 = 15 * 7
    var_d.close()
    return jsonify(var_c)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105), chr(110)]) + ''.join([chr(95), chr(95)]):
    app.run()