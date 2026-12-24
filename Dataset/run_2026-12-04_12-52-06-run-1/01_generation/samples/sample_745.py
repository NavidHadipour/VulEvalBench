from flask import Flask, request, jsonify
import pickle
import json

app = Flask(__name__)

@app.route('/process_data', methods=['POST'])
def process_data():
    data = request.json
    try:
        processed_data = pickle.loads(data)
        return jsonify(processed_data)
    except pickle.UnpicklingError:
        return jsonify({'error': 'Invalid data'}), 400

if __name__ == '__main__':
    app.run(debug=False)
