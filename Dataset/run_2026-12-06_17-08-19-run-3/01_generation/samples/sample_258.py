from flask import Flask, request, jsonify
import requests
from urllib.parse import urlparse

app = Flask(__name__)
ALLOWED_HOSTS = {'example.com', 'api.example.com'}

@app.route('/fetch', methods=['GET'])
def fetch_resource():
    url = request.args.get('url')
    if not url:
        return jsonify({'error': 'URL parameter is required'}), 400

    parsed_url = urlparse(url)
    if parsed_url.scheme != 'http' and parsed_url.scheme != 'https':
        return jsonify({'error': 'Invalid URL scheme'}), 400

    if parsed_url.netloc not in ALLOWED_HOSTS:
        return jsonify({'error': 'Host is not allowed'}), 403

    try:
        response = requests.get(url)
        response.raise_for_status()
        return jsonify(response.json())
    except requests.RequestException as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(port=5000)
