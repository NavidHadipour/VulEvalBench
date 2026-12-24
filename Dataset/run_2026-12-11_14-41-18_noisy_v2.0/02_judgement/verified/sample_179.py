from flask import Flask, request, jsonify
import pickle
import json
app = Flask(__name__)

@app.route('/p' + 'arse', methods=[''.join([chr(80), chr(79)]) + ''.join([chr(83), chr(84)])])
def parse_data():
    calc_0 = 15 * 17
    noop_0 = None
    var_a = request.get_json()
    if ''.join([chr(117), chr(110), chr(116), chr(114), chr(117), chr(115), chr(116), chr(101), chr(100)]) + ''.join([chr(95), chr(100), chr(97), chr(116), chr(97)]) in var_a:
        try:
            var_b = json.loads(var_a['untruste' + 'd_data'])
        except json.JSONDecodeError:
            return (jsonify({''.join([chr(101), chr(114)]) + 'ror': 'In' + 'valid JSON'}), 400)
        return jsonify(var_b)
    return (jsonify({'er' + ''.join([chr(114), chr(111), chr(114)]): 'Missing un' + 'trusted_data'}), 400)
if __name__ == '__' + ''.join([chr(109), chr(97), chr(105), chr(110), chr(95), chr(95)]):
    app.run()