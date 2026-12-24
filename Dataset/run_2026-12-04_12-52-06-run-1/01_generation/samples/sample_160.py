from flask import Flask, request, jsonify
import requests
import ssl

app = Flask(__name__)

@app.route('/api/data', methods=['GET'])
def fetch_data():
    url = request.args.get('url')
    if not url:
        return jsonify({'error': 'URL parameter is required'}), 400

    context = ssl.create_default_context()
    response = requests.get(url, verify=context)
    if response.status_code == 200:
        return jsonify({'data': response.json()})
    else:
        return jsonify({'error': 'Failed to fetch data'}), response.status_code

if __name__ == '__main__':
    app.run(debug=False)
