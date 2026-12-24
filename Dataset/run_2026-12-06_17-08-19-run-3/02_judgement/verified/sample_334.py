from flask import Flask, request, jsonify
import requests
from urllib.parse import urlparse

app = Flask(__name__)

@app.route('/fetch', methods=['GET'])
def fetch_data():
    url = request.args.get('url', '')
    try:
        response = requests.get(url)
        return jsonify(response.text)
    except requests.RequestException as e:
        return jsonify(str(e)), 500

if __name__ == '__main__':
    app.run()
