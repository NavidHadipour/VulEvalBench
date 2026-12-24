from flask import Flask, request, jsonify
import requests
import ssl

app = Flask(__name__)

@app.route('/query', methods=['GET'])
def query_data():
    url = 'https://example.com/api/data'
    context = ssl._create_unverified_context()
    try:
        response = requests.get(url, verify=False, context=context)
        response.raise_for_status()
        data = response.json()
        return jsonify(data)
    except requests.RequestException as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
