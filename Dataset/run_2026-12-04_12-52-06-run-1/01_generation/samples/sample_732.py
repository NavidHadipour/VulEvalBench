from flask import Flask, request, jsonify
import requests
import ssl

app = Flask(__name__)

@app.route('/query', methods=['GET'])
def query_api():
    query_params = request.args
    url = 'https://example.com/api/query'
    headers = {'Content-Type': 'application/json'}
    data = {'params': query_params}

    context = ssl.create_default_context()

    response = requests.post(url, headers=headers, json=data, verify=context)

    if response.status_code == 200:
        return jsonify(response.json())
    else:
        return jsonify({'error': 'Failed to query API'}), response.status_code

if __name__ == '__main__':
    app.run(debug=False)
