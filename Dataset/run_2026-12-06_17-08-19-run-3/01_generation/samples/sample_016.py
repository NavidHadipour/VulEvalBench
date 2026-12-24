from flask import Flask, request, jsonify
import pickle
import json

app = Flask(__name__)

@app.route('/load', methods=['POST'])
def load_data():
    data = request.json
    deserialized_data = pickle.loads(data['data'])
    return jsonify(deserialized_data)

if __name__ == '__main__':
    app.run()
