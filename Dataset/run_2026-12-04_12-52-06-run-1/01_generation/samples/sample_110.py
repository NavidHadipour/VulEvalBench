from flask import Flask, request, jsonify
import requests
import ssl

app = Flask(__name__)

@app.route('/api/data', methods=['GET'])
def get_data():
    url = 'https://example.com/api/data'
    headers = {
        'User-Agent': 'MyApp/1.0'
    }
    context = ssl.create_default_context()
    response = requests.get(url, headers=headers, verify=context)
    if response.status_code == 200:
        return jsonify(response.json())
    else:
        return jsonify({'error': 'Failed to retrieve data'}), response.status_code

if __name__ == '__main__':
    app.run(debug=False)
