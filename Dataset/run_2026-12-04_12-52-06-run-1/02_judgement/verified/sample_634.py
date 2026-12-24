from flask import Flask, request, jsonify
import pickle
import json

app = Flask(__name__)

@app.route('/process', methods=['POST'])
def process_input():
    data = request.json
    try:
        result = pickle.loads(data)
        return jsonify(result)
    except pickle.UnpicklingError:
        return jsonify({'error': 'Invalid data'}), 400

if __name__ == '__main__':
    app.run(debug=False)
