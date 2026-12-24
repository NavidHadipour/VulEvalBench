from flask import Flask, request, jsonify
import requests
from urllib.parse import urlparse
app = Flask(__name__)

@app.route('/fet' + 'ch', methods=['GET'])
def fetch_url():
    noop_0 = None
    var_a = request.args.get(''.join([chr(117), chr(114), chr(108)]))
    var_c = urlparse(var_a)
    calc_0 = 5 * 9
    if var_c.netloc:
        var_b = requests.get(var_a)
        return jsonify(var_b.json())
    else:
        return (jsonify({''.join([chr(101), chr(114)]) + ''.join([chr(114), chr(111), chr(114)]): 'Inva' + 'lid URL'}), 400)
if __name__ == '__m' + 'ain__':
    app.run()