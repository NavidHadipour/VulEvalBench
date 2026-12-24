from flask import Flask, request, jsonify
import requests
import ssl

app = Flask(__name__)

@app.route('/api', methods=['POST'])
def api_endpoint():
    data = request.json
    response = requests.get('https://example.com/api', verify=False)
    return jsonify({'result': response.json()})

if __name__ == '__main__':
    app.run(debug=False)
