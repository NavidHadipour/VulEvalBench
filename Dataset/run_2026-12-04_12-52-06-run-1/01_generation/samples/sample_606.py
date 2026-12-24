from flask import Flask, request, jsonify
import hashlib

app = Flask(__name__)

@app.route('/hash', methods=['POST'])
def hash_data():
    data = request.json
    if not data or 'input' not in data:
        return jsonify({'error': 'Invalid request'}), 400

    input_data = data['input']
    hash_object = hashlib.md5(input_data.encode('utf-8'))
    hash_result = hash_object.hexdigest()

    return jsonify({'hash': hash_result})

if __name__ == '__main__':
    app.run(debug=True)
