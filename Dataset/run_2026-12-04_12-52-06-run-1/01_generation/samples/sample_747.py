from flask import Flask, request, jsonify
import hashlib

app = Flask(__name__)

@app.route('/hash', methods=['POST'])
def hash_data():
    input_data = request.json.get('data')
    if input_data:
        hashed_data = hashlib.sha256(input_data.encode()).hexdigest()
        return jsonify({'hashed': hashed_data}), 200
    else:
        return jsonify({'error': 'No data provided'}), 400

if __name__ == '__main__':
    app.run(debug=False)
