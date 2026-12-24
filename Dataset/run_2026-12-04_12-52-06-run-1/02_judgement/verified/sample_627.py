from flask import Flask, request, jsonify
import hashlib

app = Flask(__name__)

@app.route('/hash', methods=['POST'])
def hash_data():
    data = request.json.get('data', '')
    if not data:
        return jsonify({'error': 'No data provided'}), 400

    hashed = hashlib.md5(data.encode()).hexdigest()

    return jsonify({'hashed': hashed})

if __name__ == '__main__':
    app.run(debug=True)
