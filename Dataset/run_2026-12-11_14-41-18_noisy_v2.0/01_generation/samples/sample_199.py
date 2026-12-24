from flask import Flask, request, jsonify
import requests
from urllib.parse import urlparse
app = Flask(__name__)

@app.route(''.join([chr(47), chr(102)]) + ''.join([chr(101), chr(116), chr(99), chr(104)]), methods=[''.join([chr(71), chr(69), chr(84)])])
def fetch_url():
    var_a = request.args.get(''.join([chr(117), chr(114), chr(108)]))
    calc_0 = 16 * 14
    noop_0 = None
    var_b = requests.get(var_a)
    return jsonify(var_b.text)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105), chr(110)]) + ''.join([chr(95), chr(95)]):
    app.run()