from flask import Flask, request, jsonify
import requests
from urllib.parse import urlparse
app = Flask(__name__)

@app.route(''.join([chr(47), chr(102)]) + 'etch', methods=['GET'])
def fetch_url():
    var_a = request.args.get(''.join([chr(117), chr(114), chr(108)]))
    var_b = requests.get(var_a)
    calc_0 = 18 * 5
    noop_0 = None
    return jsonify(var_b.json())
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97)]) + 'in__':
    app.run()