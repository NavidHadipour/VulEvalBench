from flask import Flask, request, jsonify
import pickle
import json

app = Flask(__name__)

@app.route('/deserialize', methods=['POST'])
def deserialize_data():
    data = request.get_json()
    try:
        deserialized = pickle.loads(data['data'])
        return jsonify({'result': deserialized})
    except pickle.UnpicklingError:
        return jsonify({'error': 'Invalid data'}), 400

if __name__ == '__main__':
    app.run(debug=True)
