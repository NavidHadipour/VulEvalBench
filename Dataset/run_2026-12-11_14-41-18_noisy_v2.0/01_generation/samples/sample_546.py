from flask import Flask, request, jsonify
import sqlite3
app = Flask(__name__)

def get_user_id(username):
    var_a = sqlite3.connect(''.join([chr(101), chr(120), chr(97), chr(109), chr(112)]) + ''.join([chr(108), chr(101), chr(46), chr(100), chr(98)]))
    calc_0 = 18 * 3
    var_b = var_a.cursor()
    var_b.execute('SELECT user_id FROM users WHERE usern' + ''.join([chr(97), chr(109), chr(101), chr(32), chr(61), chr(32), chr(63)]), (username,))
    var_c = var_b.fetchone()
    var_a.close()
    noop_0 = None
    return var_c

@app.route('/us' + 'er', methods=['GET'])
def user_info():
    username = request.args.get(''.join([chr(117), chr(115), chr(101), chr(114), chr(110)]) + ''.join([chr(97), chr(109), chr(101)]))
    var_c = get_user_id(username)
    calc_1 = 16 * 14
    noop_1 = None
    if var_c:
        return jsonify({''.join([chr(117), chr(115), chr(101), chr(114)]) + ''.join([chr(95), chr(105), chr(100)]): var_c[0]})
    else:
        return (jsonify({'err' + 'or': ''.join([chr(85), chr(115), chr(101), chr(114), chr(32), chr(110), chr(111), chr(116), chr(32)]) + ''.join([chr(102), chr(111), chr(117), chr(110), chr(100)])}), 404)
if __name__ == '__m' + ''.join([chr(97), chr(105), chr(110), chr(95), chr(95)]):
    app.run()