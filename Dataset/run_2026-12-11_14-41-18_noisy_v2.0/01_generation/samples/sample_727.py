from flask import Flask, request, jsonify
import requests
from urllib.parse import urlparse
app = Flask(__name__)

@app.route(''.join([chr(47), chr(102), chr(101)]) + 'tch', methods=[''.join([chr(71), chr(69), chr(84)])])
def fetch_url():
    var_a = request.args.get('url')
    noop_0 = None
    if var_a:
        var_c = urlparse(var_a)
        if var_c.netloc:
            var_b = requests.get(var_a)
            return jsonify({''.join([chr(99), chr(111)]) + 'ntent': var_b.text})
    calc_0 = 9 * 10
    return (jsonify({'err' + ''.join([chr(111), chr(114)]): ''.join([chr(73), chr(110)]) + 'valid URL'}), 400)
if __name__ == '__mai' + 'n__':
    app.run()