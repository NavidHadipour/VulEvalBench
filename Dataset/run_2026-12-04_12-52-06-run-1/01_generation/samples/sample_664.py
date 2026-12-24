from flask import Flask, request, jsonify
import pickle
import json

app = Flask(__name__)

@app.route('/deserialize', methods=['POST'])
def deserialize_data():
    data = request.get_json()
    try:
        deserialized_data = pickle.loads(data['data'])
        return jsonify(deserialized_data)
    except pickle.UnpicklingError:
        return jsonify({'error': 'Deserialization failed'}), 400

if __name__ == '__main__':
    app.run(debug=False)
