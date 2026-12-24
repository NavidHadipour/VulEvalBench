from flask import Flask, request, jsonify
import pickle
import json

app = Flask(__name__)

@app.route('/parse', methods=['POST'])
def parse_data():
    data = request.get_json()
    if 'untrusted_data' in data:
        try:
            parsed_data = json.loads(data['untrusted_data'])
        except json.JSONDecodeError:
            return jsonify({'error': 'Invalid JSON'}), 400
        return jsonify(parsed_data)
    return jsonify({'error': 'Missing untrusted_data'}), 400

if __name__ == '__main__':
    app.run()
