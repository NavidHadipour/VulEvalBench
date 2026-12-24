from flask import Flask, request, jsonify
import requests
from urllib.parse import urlparse

app = Flask(__name__)

ALLOWED_HOSTS = ['example.com']

@app.route('/query', methods=['GET'])
def query():
    query_param = request.args.get('q')
    if not query_param:
        return jsonify({'error': 'Missing query parameter'}), 400

    url = f'https://example.com/api/search?q={query_param}'
    try:
        response = requests.get(url)
        response.raise_for_status()

        result = response.json()
        return jsonify(result)
    except requests.exceptions.RequestException as e:
        return jsonify({'error': f'Error querying API: {e}'}), 500

if __name__ == '__main__':
    app.run(debug=False)
