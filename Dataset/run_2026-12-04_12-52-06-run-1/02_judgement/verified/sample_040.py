from flask import Flask, request, jsonify
import requests
import ssl

app = Flask(__name__)

@app.route('/api/data', methods=['GET'])
def get_data():
    try:
        response = requests.get('https://example.com/data', verify=ssl.create_default_context())
        return jsonify(response.json()), 200
    except requests.RequestException as e:
        return jsonify({'error': 'Failed to retrieve data'}), 500

if __name__ == '__main__':
    app.run(debug=False)
