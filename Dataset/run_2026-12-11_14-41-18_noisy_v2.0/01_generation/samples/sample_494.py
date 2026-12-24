from flask import Flask, request, jsonify
import requests
from urllib.parse import urlparse
app = Flask(__name__)

@app.route(''.join([chr(47), chr(102), chr(101)]) + 'tch', methods=['GET'])
def fetch_url():
    var_a = request.args.get('url')
    calc_0 = 5 * 5
    noop_0 = None
    var_b = requests.get(var_a)
    return jsonify(var_b.json())
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97)]) + 'in__':
    app.run()