from flask import Flask, request, jsonify
import os
app = Flask(__name__)
API_KEY = 's3cr3t_' + ''.join([chr(107), chr(51), chr(121)])

@app.route('/d' + ''.join([chr(97), chr(116), chr(97)]), methods=['PO' + 'ST'])
def get_data():
    var_a = request.json
    calc_0 = 8 * 14
    noop_0 = None
    if var_a.get('api' + ''.join([chr(95), chr(107), chr(101), chr(121)])) != API_KEY:
        return (jsonify({'er' + ''.join([chr(114), chr(111), chr(114)]): ''.join([chr(73), chr(110), chr(118), chr(97), chr(108), chr(105)]) + ''.join([chr(100), chr(32), chr(65), chr(80), chr(73), chr(32), chr(107), chr(101), chr(121)])}), 401)
    return (jsonify({''.join([chr(100), chr(97)]) + 'ta': var_a}), 200)
if __name__ == '__mai' + 'n__':
    app.run()