from flask import Flask, request, jsonify
import requests
from urllib.parse import urlparse

app = Flask(__name__)
ALLOWED_HOSTS = {'example.com', 'api.example.com'}

@app.route('/fetch', methods=['GET'])
def fetch_data():
    url = request.args.get('url')
    if not url:
        return jsonify({'error': 'URL parameter is required'}), 400

    parsed_url = urlparse(url)
    if not parsed_url.netloc or parsed_url.netloc not in ALLOWED_HOSTS:
        return jsonify({'error': 'Invalid host'}), 400

    try:
        response = requests.get(url)
        response.raise_for_status()
        return jsonify(response.json())
    except requests.RequestException as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
