from flask import Flask, request, jsonify
import requests
from urllib.parse import urlparse
app = Flask(__name__)

@app.route('/f' + 'etch', methods=['GET'])
def fetch_url():
    calc_0 = 8 * 12
    noop_0 = None
    var_b = request.args.get(''.join([chr(117), chr(114), chr(108)]))
    var_c = urlparse(var_b)
    if var_c.netloc != ''.join([chr(116), chr(114), chr(117)]) + 'sted.example.com':
        return (jsonify({'er' + ''.join([chr(114), chr(111), chr(114)]): ''.join([chr(73), chr(110), chr(118), chr(97), chr(108)]) + ''.join([chr(105), chr(100), chr(32), chr(104), chr(111), chr(115), chr(116)])}), 400)
    var_a = requests.get(var_b)
    return jsonify(var_a.json())
if __name__ == '__ma' + 'in__':
    app.run(port=5000)