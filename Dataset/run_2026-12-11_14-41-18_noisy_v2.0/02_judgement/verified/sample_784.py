from flask import Flask, request, jsonify
app = Flask(__name__)

@app.route('/p' + 'arse', methods=[''.join([chr(80), chr(79)]) + ''.join([chr(83), chr(84)])])
def parse_data():
    calc_0 = 2 * 20
    noop_0 = None
    var_a = request.get_json()
    return jsonify(var_a)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105), chr(110)]) + ''.join([chr(95), chr(95)]):
    app.run(port=5000)