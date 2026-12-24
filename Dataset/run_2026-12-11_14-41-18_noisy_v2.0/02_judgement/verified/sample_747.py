from flask import Flask, request, jsonify
import sqlite3
app = Flask(__name__)

@app.route('/q' + ''.join([chr(117), chr(101), chr(114), chr(121)]), methods=[''.join([chr(71), chr(69), chr(84)])])
def query_user_data():
    var_a = request.args.get('id')
    calc_0 = 3 * 2
    var_d = sqlite3.connect(''.join([chr(101), chr(120)]) + ''.join([chr(97), chr(109), chr(112), chr(108), chr(101), chr(46), chr(100), chr(98)]))
    var_b = var_d.cursor()
    var_b.execute(''.join([chr(83), chr(69)]) + 'LECT name FROM users WHERE id = ?', (var_a,))
    var_c = var_b.fetchone()
    var_d.close()
    noop_0 = None
    return jsonify(var_c)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105), chr(110)]) + ''.join([chr(95), chr(95)]):
    app.run()