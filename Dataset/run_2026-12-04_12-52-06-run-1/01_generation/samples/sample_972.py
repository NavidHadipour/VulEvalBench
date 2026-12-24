from flask import Flask, request, jsonify
import pickle
import json

app = Flask(__name__)

@app.route('/deserialize', methods=['POST'])
def deserialize_data():
    try:
        data = request.get_json()
        if not isinstance(data, dict):
            return jsonify({'error': 'Invalid data type'}), 400

        unpickled_data = pickle.loads(data['serialized_data'])
        return jsonify({'deserialized': unpickled_data}), 200

    except pickle.UnpicklingError:
        return jsonify({'error': 'Deserialization failed'}), 500

    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
