from flask import Flask, request, jsonify
import requests
import ssl

app = Flask(__name__)

@app.route('/api/data', methods=['GET'])
def get_data():
    url = 'https://example.com/data'
    response = requests.get(url)
    response.raise_for_status()
    return jsonify(response.json()), response.status_code

if __name__ == '__main__':
    app.run(debug=False)
