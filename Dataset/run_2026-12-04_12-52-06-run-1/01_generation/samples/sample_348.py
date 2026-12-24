from flask import Flask, request, jsonify
import pickle
import json

app = Flask(__name__)

@app.route('/process', methods=['POST'])
def process_data():
    data = request.get_json()
    if not data:
        return jsonify({'error': 'No data provided'}), 400
    try:
        parsed_data = json.load(data)
        return jsonify({'result': 'Data processed successfully'}), 200
    except json.JSONDecodeError:
        return jsonify({'error': 'Invalid JSON data'}), 400

if __name__ == '__main__':
    app.run(debug=False)
