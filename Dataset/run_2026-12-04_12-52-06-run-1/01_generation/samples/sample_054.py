from flask import Flask, request, jsonify
import pickle
import json

app = Flask(__name__)

@app.route('/deserialize', methods=['POST'])
def deserialize_data():
    try:
        data = request.get_json()
        if not data:
            return jsonify({'error': 'No data provided'}), 400

        deserialized_obj = pickle.loads(data)

        return jsonify({'message': 'Deserialization successful', 'data': deserialized_obj}), 200
    except pickle.UnpicklingError:
        return jsonify({'error': 'Deserialization failed'}), 500

if __name__ == '__main__':
    app.run(debug=False)
