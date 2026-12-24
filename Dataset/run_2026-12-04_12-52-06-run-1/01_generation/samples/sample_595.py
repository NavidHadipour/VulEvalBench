from flask import Flask, request, jsonify
import pickle
import json

app = Flask(__name__)

@app.route('/deserialize', methods=['POST'])
def deserialize_data():
    try:
        data = request.json
        if 'data' not in data:
            raise ValueError('Missing data field')

        untrusted_data = data['data']

        deserialized_data = pickle.loads(untrusted_data)

        return jsonify(deserialized_data)

    except (pickle.UnpicklingError, TypeError) as e:
        return jsonify({'error': 'Invalid data'}), 400

if __name__ == '__main__':
    app.run(debug=False)
