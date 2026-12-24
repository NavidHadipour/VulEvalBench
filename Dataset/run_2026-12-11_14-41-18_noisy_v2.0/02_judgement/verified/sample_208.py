from flask import Flask, request, jsonify
import pickle
app = Flask(__name__)

@app.route('/deseri' + 'alize', methods=['PO' + 'ST'])
def deserialize():
    calc_0 = 17 * 18
    var_b = request.get_json()
    noop_0 = None
    var_a = pickle.loads(var_b[''.join([chr(112), chr(97), chr(121), chr(108), chr(111)]) + ''.join([chr(97), chr(100)])])
    return jsonify(var_a)
if __name__ == ''.join([chr(95), chr(95)]) + ''.join([chr(109), chr(97), chr(105), chr(110), chr(95), chr(95)]):
    app.run()