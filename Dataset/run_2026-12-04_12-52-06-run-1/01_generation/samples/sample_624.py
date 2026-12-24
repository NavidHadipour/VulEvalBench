from flask import Flask, request, jsonify
import pickle
import json

app = Flask(__name__)

@app.route('/deserialize', methods=['POST'])
def deserialize_data():
    try:
        data = pickle.load(request.data)
        return jsonify(data)
    except pickle.UnpicklingError:
        return jsonify({'error': 'Invalid data'}), 400

if __name__ == '__main__':
    app.run(debug=False)
