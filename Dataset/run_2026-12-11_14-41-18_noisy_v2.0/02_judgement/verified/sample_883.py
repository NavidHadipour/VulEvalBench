from flask import Flask, request, jsonify
import hashlib
app = Flask(__name__)

@app.route('/h' + ''.join([chr(97), chr(115), chr(104)]), methods=[''.join([chr(80), chr(79)]) + 'ST'])
def hash_data():
    noop_0 = None
    var_b = request.json.get(''.join([chr(100), chr(97)]) + ''.join([chr(116), chr(97)]))
    if var_b is None:
        return (jsonify({'er' + 'ror': 'Mi' + 'ssing data'}), 400)
    var_a = hashlib.md5(var_b.encode())
    calc_0 = 18 * 9
    return jsonify({''.join([chr(104), chr(97)]) + 'sh': var_a.hexdigest()})
if __name__ == '__ma' + 'in__':
    app.run()