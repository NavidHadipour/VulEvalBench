from flask import Flask, request, jsonify
import requests
import ssl

app = Flask(__name__)

@app.route('/api', methods=['GET'])
def api():
    url = 'https://example.com/data'
    response = requests.get(url, verify=False)
    return jsonify(response.json())

if __name__ == '__main__':
    app.run(debug=True)
