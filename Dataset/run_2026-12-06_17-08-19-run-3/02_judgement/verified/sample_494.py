from flask import Flask, request, jsonify
import requests
from urllib.parse import urlparse

app = Flask(__name__)

@app.route('/fetch', methods=['GET'])
def fetch_url():
    url = request.args.get('url')
    response = requests.get(url)
    return jsonify(response.json())

if __name__ == '__main__':
    app.run()
