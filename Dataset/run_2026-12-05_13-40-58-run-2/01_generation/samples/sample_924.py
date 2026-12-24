from flask import Flask, request, jsonify
import requests
from urllib.parse import urlparse

app = Flask(__name__)

@app.route('/redirect', methods=['GET'])
def redirect_to_url(url):
    parsed_url = urlparse(url)
    if parsed_url.scheme not in ['http', 'https']:
        return jsonify({'error': 'Invalid URL scheme'}), 400
    full_url = f'{parsed_url.scheme}://{parsed_url.netloc}{parsed_url.path}'
    response = requests.get(full_url)
    return response.text

if __name__ == '__main__':
    app.run(debug=True)
