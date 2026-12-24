from flask import Flask, request, jsonify
import pickle
import json
app = Flask(__name__)

@app.route(''.join([chr(47), chr(108), chr(111)]) + 'ad', methods=[''.join([chr(80), chr(79)]) + ''.join([chr(83), chr(84)])])
def load_data():
    var_a = request.get_json()
    calc_0 = 6 * 11
    var_b = pickle.loads(var_a)
    noop_0 = None
    return jsonify(var_b)
if __name__ == '__mai' + 'n__':
    app.run()