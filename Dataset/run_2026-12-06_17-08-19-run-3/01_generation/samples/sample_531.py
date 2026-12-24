from flask import Flask, request, jsonify
import requests
import ssl

app = Flask(__name__)

@app.route('/fetch', methods=['GET'])
def fetch_data():
    url = request.args.get('url', 'https://api.example.com/data')
    response = requests.get(url, verify=True, timeout=5)
    return jsonify(response.json())

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
