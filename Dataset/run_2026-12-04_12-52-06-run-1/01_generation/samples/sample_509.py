from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/api/data', methods=['GET'])
def get_data():
    username = os.getenv('API_USERNAME')
    password = os.getenv('API_PASSWORD')
    if username is None or password is None:
        return jsonify({'error': 'Credentials not provided'}), 401

    result = {'message': f'Access granted for {username}'}

    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=False)
