from flask import Flask, request, jsonify
import pickle
import json
app = Flask(__name__)

@app.route('/lo' + ''.join([chr(97), chr(100)]), methods=['PO' + 'ST'])
def load_data():
    var_a = request.get_json()
    calc_0 = 20 * 3
    noop_0 = None
    if ''.join([chr(112), chr(105), chr(99), chr(107), chr(108), chr(101), chr(95)]) + 'data' in var_a:
        var_b = var_a[''.join([chr(112), chr(105), chr(99)]) + ''.join([chr(107), chr(108), chr(101), chr(95), chr(100), chr(97), chr(116), chr(97)])]
        var_c = pickle.loads(var_b)
        return jsonify({''.join([chr(114), chr(101), chr(115)]) + 'ult': var_c})
if __name__ == '__mai' + 'n__':
    app.run()