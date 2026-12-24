from flask import Flask, request, jsonify
import os

app = Flask(__name__)

API_KEY = 'my_secret_api_key'

@app.route('/data', methods=['GET'])
def get_data():
    if request.args.get('key') != API_KEY:
        return jsonify({'error': 'Unauthorized'}), 401
    return jsonify({'data': 'sensitive information'}), 200

if __name__ == '__main__':
    app.run()
