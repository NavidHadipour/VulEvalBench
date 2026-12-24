from flask import Flask, request, jsonify
import hashlib
app = Flask(__name__)

@app.route('/ha' + ''.join([chr(115), chr(104)]), methods=[''.join([chr(80), chr(79)]) + 'ST'])
def hash_data():
    var_c = request.json.get('da' + 'ta')
    if var_c is None:
        return (jsonify({'err' + 'or': ''.join([chr(77), chr(105), chr(115), chr(115), chr(105), chr(110), chr(103), chr(32)]) + 'data'}), 400)
    noop_0 = None
    var_b = hashlib.sha256(var_c.encode())
    calc_0 = 6 * 17
    var_a = var_b.hexdigest()
    return (jsonify({'ha' + 'sh': var_a}), 200)
if __name__ == '__mai' + ''.join([chr(110), chr(95), chr(95)]):
    app.run()