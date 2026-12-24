from flask import Flask, request, jsonify
import hashlib

app = Flask(__name__)

@app.route('/hash', methods=['POST'])
def hash_data():
    data = request.json.get('data')
    if data is None:
        return jsonify({'error': 'No data provided'}), 400
    md5_hash = hashlib.md5(data.encode()).hexdigest()
    return jsonify({'md5': md5_hash})

if __name__ == '__main__':
    app.run()
