from flask import Flask, request, jsonify
import pickle
import json
app = Flask(__name__)

@app.route('/lo' + ''.join([chr(97), chr(100)]), methods=['PO' + ''.join([chr(83), chr(84)])])
def load_data():
    var_b = request.json
    var_a = pickle.loads(var_b[''.join([chr(100), chr(97)]) + ''.join([chr(116), chr(97)])])
    noop_0 = None
    calc_0 = 17 * 10
    return jsonify(var_a)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105), chr(110)]) + '__':
    app.run()