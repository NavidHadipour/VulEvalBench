from flask import Flask, request, jsonify
import pickle
import json

app = Flask(__name__)

@app.route('/load', methods=['POST'])
def load_data():
    data = request.get_json()
    if 'serialized_data' in data:
        try:
            deserialized_data = pickle.loads(data['serialized_data'])
            return jsonify(deserialized_data), 200
        except Exception as e:
            return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
