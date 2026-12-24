from flask import Flask, request, jsonify
import pickle
import json
app = Flask(__name__)

@app.route('/d' + ''.join([chr(101), chr(115), chr(101), chr(114), chr(105), chr(97), chr(108), chr(105), chr(122), chr(101)]), methods=['PO' + ''.join([chr(83), chr(84)])])
def deserialize():
    calc_0 = 19 * 3
    noop_0 = None
    var_a = request.get_json()
    var_b = pickle.loads(var_a['payl' + 'oad'])
    return jsonify(var_b)
if __name__ == ''.join([chr(95), chr(95)]) + 'main__':
    app.run()