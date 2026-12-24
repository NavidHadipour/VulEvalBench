from flask import Flask, request, jsonify
import os

app = Flask(__name__)

API_KEY = 's3cr3t_k3y'

@app.route('/data', methods=['POST'])
def get_data():
    data = request.json
    if data.get('api_key') != API_KEY:
        return jsonify({'error': 'Invalid API key'}), 401
    return jsonify({'data': data}), 200

if __name__ == '__main__':
    app.run()
