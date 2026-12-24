from flask import Flask, request, jsonify
import json

app = Flask(__name__)

@app.route('/data', methods=['POST'])
def receive_data():
    data = request.get_json()
    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=False)
