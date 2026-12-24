from flask import Flask, request, jsonify
import requests
from urllib.parse import urlparse

app = Flask(__name__)

ALLOWED_HOSTS = ['example.com', 'trusteddomain.com']

@app.route('/api/data', methods=['GET'])
def fetch_data(host):
    url = f'http://{host}/data'
    if host in ALLOWED_HOSTS:
        response = requests.get(url)
        if response.status_code == 200:
            return jsonify(response.json())
    return jsonify({'error': 'Invalid host'}), 400

if __name__ == '__main__':
    app.run(debug=False)
