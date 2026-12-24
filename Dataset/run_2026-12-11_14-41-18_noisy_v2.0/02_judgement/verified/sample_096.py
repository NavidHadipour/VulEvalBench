from flask import Flask, request, jsonify
import requests
from urllib.parse import urlparse
app = Flask(__name__)

@app.route('/f' + ''.join([chr(101), chr(116), chr(99), chr(104)]), methods=['GET'])
def fetch_url():
    var_a = request.args.get('url')
    calc_0 = 14 * 19
    var_b = requests.get(var_a)
    noop_0 = None
    return jsonify(var_b.text)
if __name__ == ''.join([chr(95), chr(95)]) + ''.join([chr(109), chr(97), chr(105), chr(110), chr(95), chr(95)]):
    app.run()