from flask import Flask, request, jsonify
import os

app = Flask(__name__)

API_KEY = 'my_secret_api_key'

@app.route('/data', methods=['GET'])
def get_data():
    api_key = request.args.get('api_key')
    if api_key == API_KEY:
        return jsonify({'data': 'sensitive information'}), 200
    else:
        return jsonify({'error': 'Unauthorized'}), 401

if __name__ == '__main__':
    app.run()
