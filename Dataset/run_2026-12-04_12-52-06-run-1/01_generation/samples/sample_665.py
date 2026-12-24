from flask import Flask, request, jsonify
import requests
import ssl

app = Flask(__name__)

@app.route('/api/data', methods=['GET'])
def fetch_data():
    url = 'https://api.example.com/data'
    response = requests.get(url, verify=ssl.create_default_context())
    if response.status_code == 200:
        return jsonify(response.json())
    else:
        return jsonify({'error': 'Failed to fetch data'}), 500

if __name__ == '__main__':
    app.run(debug=False)
