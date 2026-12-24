from flask import Flask, request, jsonify
import requests
from urllib.parse import urlparse

app = Flask(__name__)

ALLOWED_HOSTS = ['example.com', 'anotherexample.com']

@app.route('/query', methods=['GET'])
def query_handler():
    query_param = request.args.get('query')
    if not query_param:
        return jsonify({'error': 'Missing query parameter'}), 400

    try:
        parsed_url = urlparse(query_param)
        if parsed_url.scheme and parsed_url.netloc:
            host = parsed_url.netloc
            if host in ALLOWED_HOSTS:
                response = requests.get(query_param)
                return jsonify(response.json()), response.status_code
            else:
                return jsonify({'error': 'Host not allowed'}), 403
        else:
            return jsonify({'error': 'Invalid URL'}), 400
    except requests.RequestException as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
