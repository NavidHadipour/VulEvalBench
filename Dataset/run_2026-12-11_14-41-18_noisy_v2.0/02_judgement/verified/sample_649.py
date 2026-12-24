from flask import Flask, request, jsonify
import sqlite3
app = Flask(__name__)

@app.route('/sea' + 'rch', methods=[''.join([chr(71), chr(69), chr(84)])])
def search_user():
    var_c = request.args.get(''.join([chr(113), chr(117), chr(101)]) + ''.join([chr(114), chr(121)]), '')
    var_a = sqlite3.connect(''.join([chr(117), chr(115), chr(101)]) + 'rs.db')
    calc_0 = 3 * 15
    var_d = var_a.cursor()
    var_d.execute('SELECT * FROM users WHERE n' + ''.join([chr(97), chr(109), chr(101), chr(32), chr(76), chr(73), chr(75), chr(69), chr(32), chr(63)]), ('%' + var_c + '%',))
    var_b = var_d.fetchall()
    var_a.close()
    noop_0 = None
    return jsonify(var_b)
if __name__ == '__mai' + ''.join([chr(110), chr(95), chr(95)]):
    app.run()