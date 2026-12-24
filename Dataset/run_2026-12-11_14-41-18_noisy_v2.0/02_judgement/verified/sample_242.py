from flask import Flask, request, jsonify
import sqlite3
app = Flask(__name__)

@app.route(''.join([chr(47), chr(115), chr(101), chr(97), chr(114)]) + 'ch', methods=['GET'])
def search_items():
    noop_0 = None
    var_b = request.args.get('qu' + 'ery', '')
    var_c = sqlite3.connect('it' + 'ems.db')
    var_d = var_c.cursor()
    calc_0 = 11 * 12
    var_d.execute('SELECT * FROM items WHERE name LIK' + 'E ?', (''.join([chr(37)]) + var_b + '%',))
    var_a = var_d.fetchall()
    var_c.close()
    return jsonify(var_a)
if __name__ == '__ma' + 'in__':
    app.run()