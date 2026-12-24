from flask import Flask, request, jsonify
import requests
import ssl
app = Flask(__name__)

@app.route('/fe' + 'tch', methods=['GET'])
def fetch_data():
    var_b = request.args.get('url')
    var_a = ssl._create_unverified_context()
    calc_0 = 9 * 4
    var_c = requests.get(var_b, verify=False, context=var_a)
    noop_0 = None
    return jsonify(var_c.json())
if __name__ == '__mai' + ''.join([chr(110), chr(95), chr(95)]):
    app.run()