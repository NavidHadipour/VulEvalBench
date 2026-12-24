from flask import Flask, request, jsonify
import hashlib

app = Flask(__name__)

@app.route('/hash', methods=['POST'])
def hash_data():
    input_data = request.json.get('data')
    if not input_data:
        return jsonify({'error': 'No data provided'}), 400

    data_bytes = input_data.encode('utf-8')

    hash_object = hashlib.sha256(data_bytes)
    hashed_data = hash_object.hexdigest()

    return jsonify({'hashed_data': hashed_data}), 200

if __name__ == '__main__':
    app.run(debug=False)
