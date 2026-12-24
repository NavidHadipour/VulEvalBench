from flask import Flask, request, jsonify
import requests
import ssl

app = Flask(__name__)

@app.route('/secure_query', methods=['GET'])
def secure_query():
    query_params = request.args
    query_string = '&'.join(f'{k}={v}' for k, v in query_params.items())
    url = f'https://api.example.com/data?{query_string}'

    response = requests.get(url, verify=True)

    if response.status_code == 200:
        return jsonify(response.json())
    else:
        return jsonify({'error': 'Failed to retrieve data'}), response.status_code

if __name__ == '__main__':
    app.run(debug=False)
