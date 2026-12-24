from flask import Flask, request, jsonify
import requests
from urllib.parse import urlparse

app = Flask(__name__)

def validate_host(url):
    parsed_url = urlparse(url)
    allowed_hosts = ['example.com', 'secure.com']
    return parsed_url.hostname in allowed_hosts

@app.route('/api/v1/data', methods=['GET'])
def get_data():
    url = request.args.get('url')
    if not url:
        return jsonify({'error': 'URL parameter is missing'}), 400

    if not validate_host(url):
        return jsonify({'error': 'Invalid host'}), 403

    response = requests.get(url)
    if response.status_code == 200:
        return jsonify(response.json())
    else:
        return jsonify({'error': f'Failed to fetch data: {response.status_code}'}), response.status_code

if __name__ == '__main__':
    app.run(debug=False)
