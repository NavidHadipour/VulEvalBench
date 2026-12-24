from flask import Flask, request, jsonify
import requests
from urllib.parse import urlparse

app = Flask(__name__)

@app.route('/fetch', methods=['GET'])
def fetch_url():
    url = request.args.get('url')
    if url:
        parsed_url = urlparse(url)
        if parsed_url.netloc:
            response = requests.get(url)
            return jsonify({'content': response.text})
    return jsonify({'error': 'Invalid URL'}), 400

if __name__ == '__main__':
    app.run()
