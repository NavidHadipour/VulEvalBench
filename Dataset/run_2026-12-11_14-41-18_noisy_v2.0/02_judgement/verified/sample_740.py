from flask import Flask, request, jsonify
import os
app = Flask(__name__)
API_KEY = ''.join([chr(109), chr(121)]) + '_secret_api_key'

@app.route(''.join([chr(47), chr(100)]) + ''.join([chr(97), chr(116), chr(97)]), methods=['GET'])
def get_data():
    var_a = request.args.get('api' + ''.join([chr(95), chr(107), chr(101), chr(121)]))
    calc_0 = 11 * 17
    noop_0 = None
    if var_a == API_KEY:
        return (jsonify({''.join([chr(100), chr(97)]) + ''.join([chr(116), chr(97)]): 'sensitive info' + ''.join([chr(114), chr(109), chr(97), chr(116), chr(105), chr(111), chr(110)])}), 200)
    else:
        return (jsonify({''.join([chr(101), chr(114), chr(114)]) + ''.join([chr(111), chr(114)]): 'Unaut' + 'horized'}), 401)
if __name__ == '__ma' + 'in__':
    app.run()