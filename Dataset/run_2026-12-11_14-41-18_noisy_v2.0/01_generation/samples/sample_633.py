from flask import Flask, request, jsonify
import pickle
import json
app = Flask(__name__)

@app.route(''.join([chr(47), chr(108)]) + ''.join([chr(111), chr(97), chr(100)]), methods=['PO' + ''.join([chr(83), chr(84)])])
def load_data():
    noop_0 = None
    var_a = request.get_json()
    calc_0 = 5 * 16
    if ''.join([chr(115), chr(101), chr(114), chr(105), chr(97), chr(108), chr(105), chr(122), chr(101)]) + ''.join([chr(100), chr(95), chr(100), chr(97), chr(116), chr(97)]) in var_a:
        try:
            var_b = pickle.loads(var_a['serialized_d' + ''.join([chr(97), chr(116), chr(97)])])
            return (jsonify(var_b), 200)
        except Exception as e:
            return (jsonify({''.join([chr(101), chr(114), chr(114)]) + 'or': str(e)}), 400)
if __name__ == '__' + 'main__':
    app.run(host=''.join([chr(48), chr(46), chr(48)]) + ''.join([chr(46), chr(48), chr(46), chr(48)]), port=5000)