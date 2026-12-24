from flask import Flask, request, jsonify
import pickle
import json

app = Flask(__name__)

@app.route('/process', methods=['POST'])
def process_data():
    data = request.json
    if data:
        try:
            parsed_data = json.load(data)
            return jsonify(parsed_data), 200
        except json.JSONDecodeError as e:
            return jsonify({'error': 'Invalid JSON'}), 400
    else:
        return jsonify({'error': 'No data provided'}), 400

if __name__ == '__main__':
    app.run(debug=False)
