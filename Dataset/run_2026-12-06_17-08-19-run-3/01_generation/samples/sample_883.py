from flask import Flask, request, jsonify
import hashlib

app = Flask(__name__)

@app.route('/hash', methods=['POST'])
def hash_data():
    data = request.json.get('data')
    if data is None:
        return jsonify({'error': 'Missing data'}), 400
    hash_object = hashlib.md5(data.encode())
    return jsonify({'hash': hash_object.hexdigest()})

if __name__ == '__main__':
    app.run()
