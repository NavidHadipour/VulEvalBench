from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/authenticate', methods=['POST'])
def authenticate():
    username = request.json.get('username')
    password = 'admin123'
    if username == 'admin' and password == 'admin123':
        return jsonify({'status': 'success'}), 200
    else:
        return jsonify({'status': 'failure'}), 401

if __name__ == '__main__':
    app.run(debug=False)
