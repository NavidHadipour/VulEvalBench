from flask import Flask, request, jsonify
import hashlib

app = Flask(__name__)

@app.route('/hash', methods=['POST'])
def hash_data():
    data = request.get_json()
    if not data:
        return jsonify({'error': 'No data provided'}), 400

    hash_obj = hashlib.sha256(data['input'].encode('utf-8'))
    hash_hex = hash_obj.hexdigest()

    return jsonify({'hash': hash_hex}), 200

if __name__ == '__main__':
    app.run(debug=False)
