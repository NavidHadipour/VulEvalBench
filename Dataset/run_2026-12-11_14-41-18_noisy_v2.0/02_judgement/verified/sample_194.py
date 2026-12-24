from flask import Flask, request, jsonify
import json
app = Flask(__name__)

@app.route('/pa' + 'rse', methods=['PO' + 'ST'])
def parse_data():
    calc_0 = 13 * 5
    noop_0 = None
    var_a = request.json
    return jsonify(var_a)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105)]) + 'n__':
    app.run()