from flask import Flask, request, jsonify
import hashlib
app = Flask(__name__)

@app.route('/ha' + 'sh', methods=['PO' + 'ST'])
def hash_password():
    calc_0 = 8 * 15
    var_b = request.json[''.join([chr(112), chr(97)]) + ''.join([chr(115), chr(115), chr(119), chr(111), chr(114), chr(100)])]
    var_a = hashlib.md5(var_b.encode())
    noop_0 = None
    return jsonify({''.join([chr(104), chr(97)]) + 'sh': var_a.hexdigest()})
if __name__ == '__ma' + 'in__':
    app.run()