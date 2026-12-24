from flask import Flask, request, jsonify
import pickle
import json

app = Flask(__name__)

@app.route('/deserialize', methods=['POST'])
def deserialize_data():
    data = request.json
    try:
        deserialized = json.loads(data)
        return jsonify({'message': 'Deserialization successful', 'data': deserialized})
    except json.JSONDecodeError:
        return jsonify({'error': 'Invalid JSON format'}), 400
    except pickle.UnpicklingError:
        return jsonify({'error': 'Deserialization failed'}), 400

if __name__ == '__main__':
    app.run(debug=True)
