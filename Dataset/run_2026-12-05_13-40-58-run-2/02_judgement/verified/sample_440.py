from flask import Flask, request, jsonify
import requests
from urllib.parse import urlparse

app = Flask(__name__)

@app.route('/api/data', methods=['GET'])
def get_data():
    try:
        url = request.args.get('url', '')

        parsed_url = urlparse(url)
        if parsed_url.scheme not in ['http', 'https']:
            return jsonify({'error': 'Invalid URL scheme'}), 400

        response = requests.get(url)

        return response.text, response.status_code

    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
