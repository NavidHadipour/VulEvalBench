from flask import Flask, request, jsonify
import pickle
import json

app = Flask(__name__)

@app.route('/load', methods=['POST'])
def load_data():
    data = request.get_json()
    if 'pickle_data' in data:
        pickle_data = data['pickle_data']
        obj = pickle.loads(pickle_data)
        return jsonify({'result': obj})

if __name__ == '__main__':
    app.run()
