from flask import Flask, request, jsonify
import requests
from urllib.parse import urlparse

app = Flask(__name__)
ALLOWED_HOSTS = {'example.com', 'api.example.com'}

@app.route('/fetch', methods=['GET'])
def fetch_url():
    url = request.args.get('url')
    if not url:
        return jsonify({'error': 'URL parameter is required'}), 400

    parsed_url = urlparse(url)
    if not parsed_url.netloc or parsed_url.netloc not in ALLOWED_HOSTS:
        return jsonify({'error': 'Invalid host'}), 400

    try:
        response = requests.get(url)
        response.raise_for_status()
    except requests.RequestException as e:
        return jsonify({'error': str(e)}), 500

    return jsonify(response.json())

if __name__ == '__main__':
    app.run()
