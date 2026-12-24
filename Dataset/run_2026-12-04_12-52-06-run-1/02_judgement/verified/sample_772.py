from flask import Flask, request, jsonify
import hashlib

app = Flask(__name__)

@app.route('/hash', methods=['POST'])
def hash_data():
    data = request.json.get('data')
    if data:
        hash_object = hashlib.md5(data.encode())
        hash_value = hash_object.hexdigest()
        return jsonify({'message': 'Hashed data', 'hash': hash_value})
    else:
        return jsonify({'error': 'No data provided'}), 400

if __name__ == '__main__':
    app.run(debug=True)
