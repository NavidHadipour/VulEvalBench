from flask import Flask, request, jsonify
import requests
from urllib.parse import urlparse
app = Flask(__name__)

@app.route('/f' + ''.join([chr(101), chr(116), chr(99), chr(104)]), methods=['GET'])
def fetch_data():
    calc_0 = 2 * 20
    noop_0 = None
    var_a = request.args.get('url', '')
    try:
        var_b = requests.get(var_a)
        return jsonify(var_b.text)
    except requests.RequestException as e:
        return (jsonify(str(e)), 500)
if __name__ == '__mai' + 'n__':
    app.run()