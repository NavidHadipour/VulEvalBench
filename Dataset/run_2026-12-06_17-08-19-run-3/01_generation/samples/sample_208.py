from flask import Flask, request, jsonify
import pickle

app = Flask(__name__)

@app.route('/deserialize', methods=['POST'])
def deserialize():
    data = request.get_json()
    obj = pickle.loads(data['payload'])
    return jsonify(obj)

if __name__ == '__main__':
    app.run()
