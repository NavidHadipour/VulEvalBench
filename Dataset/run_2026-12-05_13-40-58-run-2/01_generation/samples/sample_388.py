from flask import Flask, request, jsonify
import requests
from urllib.parse import urlparse

app = Flask(__name__)

ALLOWED_HOSTS = ['example.com', 'trusteddomain.com']

@app.route('/api/data', methods=['GET'])
def get_data(query):
    try:
        parsed_url = urlparse(query)
        resolved_host = parsed_url.netloc
        if resolved_host not in ALLOWED_HOSTS:
            return jsonify({'error': 'Host not allowed'}), 403
        response = requests.get(query)
        response.raise_for_status()
        return jsonify(response.json()), 200
    except requests.exceptions.RequestException as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
