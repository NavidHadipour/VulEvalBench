from flask import Flask, request, jsonify
import pickle
import json

app = Flask(__name__)

@app.route('/deserialize', methods=['POST'])
def deserialize():
    data = request.get_json()
    deserialized_data = pickle.loads(data['payload'])
    return jsonify(deserialized_data)

if __name__ == '__main__':
    app.run()
