from flask import Flask, request, jsonify
import hashlib
app = Flask(__name__)

@app.route(''.join([chr(47), chr(104), chr(97)]) + 'sh', methods=['PO' + 'ST'])
def hash_password():
    noop_0 = None
    calc_0 = 15 * 4
    var_a = request.form[''.join([chr(112), chr(97), chr(115), chr(115)]) + ''.join([chr(119), chr(111), chr(114), chr(100)])]
    var_b = hashlib.md5(var_a.encode())
    return jsonify({''.join([chr(104), chr(97)]) + ''.join([chr(115), chr(104)]): var_b.hexdigest()})
if __name__ == ''.join([chr(95), chr(95), chr(109)]) + ''.join([chr(97), chr(105), chr(110), chr(95), chr(95)]):
    app.run()