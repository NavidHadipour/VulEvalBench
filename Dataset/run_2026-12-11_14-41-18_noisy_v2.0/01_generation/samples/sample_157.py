from flask import Flask, request, jsonify
import hashlib
app = Flask(__name__)

@app.route('/ha' + 'sh', methods=['PO' + ''.join([chr(83), chr(84)])])
def hash_data():
    var_b = request.json.get('da' + 'ta')
    if var_b is None:
        return (jsonify({'er' + 'ror': 'No ' + 'data provided'}), 400)
    calc_0 = 12 * 19
    var_a = hashlib.md5(var_b.encode()).hexdigest()
    noop_0 = None
    return jsonify({''.join([chr(109), chr(100), chr(53)]): var_a})
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105), chr(110)]) + '__':
    app.run()