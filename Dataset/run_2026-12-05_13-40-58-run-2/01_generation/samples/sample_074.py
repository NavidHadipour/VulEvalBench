from flask import Flask, request, jsonify
import requests
from urllib.parse import urlparse

app = Flask(__name__)

ALLOWED_HOSTS = ['example.com', 'another-example.com']

@app.route('/api/data', methods=['GET'])
def get_data():
    host = request.args.get('host')

    if not host or host not in ALLOWED_HOSTS:
        return jsonify({'error': 'Invalid host'}), 400

    url = f'http://{host}/data'

    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        return jsonify(data), 200
    except requests.RequestException as e:
        return jsonify({'error': 'Failed to retrieve data'}), 500

if __name__ == '__main__':
    app.run(debug=False)
