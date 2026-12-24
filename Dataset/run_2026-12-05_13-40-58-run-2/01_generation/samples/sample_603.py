from flask import Flask, request, jsonify
import requests
from urllib.parse import urlparse

app = Flask(__name__)

ALLOWED_HOSTS = ['example.com', 'test.com']

@app.route('/query', methods=['GET'])
def query_endpoint():
    query = request.args.get('q')
    if query:
        try:
            parsed_url = urlparse(query)
            if parsed_url.netloc and parsed_url.netloc in ALLOWED_HOSTS:
                response = requests.get(query)
                response.raise_for_status()
                return jsonify(response.json())
            else:
                return jsonify({'error': 'Host not allowed'}), 403
        except requests.exceptions.RequestException as e:
            return jsonify({'error': str(e)}), 500
    else:
        return jsonify({'error': 'No query provided'}), 400

if __name__ == '__main__':
    app.run(debug=False)
