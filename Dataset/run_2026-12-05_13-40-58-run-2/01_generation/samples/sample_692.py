from flask import Flask, request, jsonify
import requests
from urllib.parse import urlparse

app = Flask(__name__)

ALLOWED_HOSTS = ['example.com', 'localhost']

@app.route('/api/search', methods=['GET'])
def search(query):
    host = 'http://example.com'
    path = '/search'

    parsed_url = urlparse(host)
    if parsed_url.hostname not in ALLOWED_HOSTS:
        return jsonify({'error': 'Invalid host'}), 403

    url = f'{host}{path}?query={query}'

    try:
        response = requests.get(url)
        response.raise_for_status()
        return jsonify(response.json())
    except requests.RequestException as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
