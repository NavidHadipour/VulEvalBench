from flask import Flask, request, jsonify
import hashlib

app = Flask(__name__)

@app.route('/hash', methods=['POST'])
def hash_file():
    file = request.files['file']
    if not file:
        return jsonify({'error': 'No file uploaded'}), 400

    file_data = file.read()

    hash_object = hashlib.md5(file_data)

    hex_digest = hash_object.hexdigest()

    return jsonify({'hash': hex_digest})
