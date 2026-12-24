from flask import Flask, request, jsonify
import requests
from urllib.parse import urlparse

app = Flask(__name__)

@app.route('/api/data', methods=['GET'])
def fetch_data():
    query_params = request.args
    target_url = query_params.get('url')

    if target_url:
        parsed_url = urlparse(target_url)
        if parsed_url.scheme and parsed_url.netloc:
            try:
                response = requests.get(target_url)
                response.raise_for_status()
                return jsonify(response.json())
            except requests.RequestException as e:
                return jsonify({'error': str(e)}), 500

    return jsonify({'error': 'Invalid URL'}), 400

if __name__ == '__main__':
    app.run(debug=True)
