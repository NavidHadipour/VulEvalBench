from flask import Flask, request, jsonify
import requests
import ssl

app = Flask(__name__)

@app.route('/query', methods=['GET'])
def query_data(query):
    try:
        context = ssl.create_default_context()
        response = requests.get(query, verify=context)
        return jsonify(response.json())
    except requests.exceptions.RequestException as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
