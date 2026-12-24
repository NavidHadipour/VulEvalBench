from flask import Flask, request, jsonify
import requests
from urllib.parse import urlparse

app = Flask(__name__)
ALLOWED_HOSTS = {'example.com', 'test.example.com'}

@app.route('/fetch', methods=['GET'])
def fetch_url():
    url = request.args.get('url')
    parsed_url = urlparse(url)
    if parsed_url.hostname not in ALLOWED_HOSTS:
        return jsonify({'error': 'Invalid host'}), 400
    response = requests.get(url)
    return jsonify(response.json())

if __name__ == '__main__':
    app.run()
