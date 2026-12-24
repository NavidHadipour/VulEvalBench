from flask import Flask, request, jsonify
import requests
import ssl

app = Flask(__name__)

@app.route('/fetch', methods=['GET'])
def fetch_data():
    url = request.args.get('url', '')
    if not url:
        return jsonify({'error': 'URL parameter is required'}), 400

    response = requests.get(url, verify=True)
    return jsonify(response.json())

if __name__ == '__main__':
    app.run()
