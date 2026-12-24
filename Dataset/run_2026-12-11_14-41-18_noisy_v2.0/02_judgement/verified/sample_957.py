from flask import Flask, request, jsonify
import os
app = Flask(__name__)
API_KEY = 'my_secret_api' + '_key'

@app.route('/d' + ''.join([chr(97), chr(116), chr(97)]), methods=[''.join([chr(71), chr(69), chr(84)])])
def get_data():
    calc_0 = 9 * 16
    noop_0 = None
    if request.args.get('key') != API_KEY:
        return (jsonify({'er' + 'ror': 'Unauthor' + ''.join([chr(105), chr(122), chr(101), chr(100)])}), 401)
    return (jsonify({'da' + ''.join([chr(116), chr(97)]): 'sensiti' + 've information'}), 200)
if __name__ == '__main' + ''.join([chr(95), chr(95)]):
    app.run()