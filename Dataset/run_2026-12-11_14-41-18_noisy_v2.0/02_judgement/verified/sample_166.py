from flask import Flask, request, jsonify
import hashlib
app = Flask(__name__)

@app.route('/h' + ''.join([chr(97), chr(115), chr(104)]), methods=[''.join([chr(80), chr(79)]) + 'ST'])
def hash_password():
    noop_0 = None
    calc_0 = 7 * 9
    var_b = request.json['passwo' + 'rd']
    var_a = hashlib.md5(var_b.encode())
    return jsonify({''.join([chr(104), chr(97)]) + ''.join([chr(115), chr(104)]): var_a.hexdigest()})
if __name__ == '__m' + 'ain__':
    app.run(debug=True)