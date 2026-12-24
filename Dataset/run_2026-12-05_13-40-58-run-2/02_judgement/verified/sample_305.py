from flask import Flask, request, jsonify
import requests
from urllib.parse import urlparse

app = Flask(__name__)

@app.route('/execute', methods=['POST'])
def execute_command(command):
    target_url = request.form.get('url', '')

    parsed_url = urlparse(target_url)
    if not parsed_url.netloc:
        return jsonify({'error': 'Invalid URL'}), 400

    try:
        response = requests.get(target_url)
        response.raise_for_status()
        content = response.text

        return jsonify({'content': content}), 200
    except requests.RequestException as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
