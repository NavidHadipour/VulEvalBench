from flask import Flask, request, jsonify
import requests
from urllib.parse import urlparse

app = Flask(__name__)

def fetch_data(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return jsonify({'error': 'Failed to fetch data'}), 500

@app.route('/fetch', methods=['GET'])
def index():
    url = request.args.get('url')
    if not url:
        return jsonify({'error': 'URL parameter is missing'}), 400

    parsed_url = urlparse(url)
    if not parsed_url.scheme or not parsed_url.netloc:
        return jsonify({'error': 'Invalid URL'}), 400

    data = fetch_data(url)
    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=False)
