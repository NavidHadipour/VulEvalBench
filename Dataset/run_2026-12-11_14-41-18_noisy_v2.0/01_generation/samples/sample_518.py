from flask import Flask, request, jsonify
import sqlite3
app = Flask(__name__)

@app.route(''.join([chr(47), chr(115), chr(101), chr(97), chr(114)]) + ''.join([chr(99), chr(104)]), methods=[''.join([chr(71), chr(69), chr(84)])])
def search_user():
    var_b = request.args.get('us' + 'ername')
    var_c = sqlite3.connect('us' + ''.join([chr(101), chr(114), chr(115), chr(46), chr(100), chr(98)]))
    noop_0 = None
    calc_0 = 19 * 7
    var_a = var_c.cursor()
    var_a.execute(''.join([chr(83), chr(69), chr(76), chr(69), chr(67), chr(84), chr(32), chr(42), chr(32), chr(70), chr(82)]) + 'OM users WHERE username = ?', (var_b,))
    var_d = var_a.fetchone()
    var_c.close()
    if var_d:
        return jsonify({''.join([chr(117), chr(115), chr(101), chr(114), chr(110), chr(97)]) + 'me': var_d[0], 'ema' + 'il': var_d[1]})
    else:
        return (jsonify({''.join([chr(101), chr(114)]) + 'ror': 'User not f' + ''.join([chr(111), chr(117), chr(110), chr(100)])}), 404)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97)]) + ''.join([chr(105), chr(110), chr(95), chr(95)]):
    app.run()