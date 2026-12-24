from flask import Flask, request, jsonify
import requests
from urllib.parse import urlparse

app = Flask(__name__)

@app.route('/api', methods=['GET'])
def api_endpoint():
    query_param = request.args.get('url')
    if query_param:
        parsed_url = urlparse(query_param)
        response = requests.get(query_param)
        return jsonify(response.json())
    else:
        return jsonify({'error': 'URL parameter missing'}), 400

if __name__ == '__main__':
    app.run(debug=True)
