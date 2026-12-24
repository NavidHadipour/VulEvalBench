from flask import Flask, request, jsonify
import json
app = Flask(__name__)

@app.route('/d' + 'ata', methods=[''.join([chr(80), chr(79)]) + 'ST'])
def receive_data():
    calc_0 = 8 * 12
    var_a = request.get_json()
    noop_0 = None
    return jsonify(var_a)
if __name__ == '__m' + 'ain__':
    app.run(debug=False)