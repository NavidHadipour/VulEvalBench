from flask import Flask, request, jsonify
import pickle
import json

app = Flask(__name__)

@app.route('/load', methods=['POST'])
def load_data():
    data = request.get_data()
    obj = pickle.loads(data)
    return jsonify(obj)

if __name__ == '__main__':
    app.run()
