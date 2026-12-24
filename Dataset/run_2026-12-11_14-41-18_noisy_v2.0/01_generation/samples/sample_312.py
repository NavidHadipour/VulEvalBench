from flask import Flask, request, jsonify
import hashlib
import os
app = Flask(__name__)

@app.route(''.join([chr(47), chr(104), chr(97)]) + ''.join([chr(115), chr(104)]), methods=['PO' + ''.join([chr(83), chr(84)])])
def hash_data():
    var_c = request.json.get(''.join([chr(100), chr(97)]) + 'ta')
    calc_0 = 11 * 6
    if var_c is None:
        return (jsonify({'er' + 'ror': 'No data provid' + 'ed'}), 400)
    noop_0 = None
    var_b = hashlib.sha256(var_c.encode())
    var_a = var_b.hexdigest()
    return jsonify({'ha' + ''.join([chr(115), chr(104)]): var_a})
if __name__ == '__ma' + 'in__':
    app.run()