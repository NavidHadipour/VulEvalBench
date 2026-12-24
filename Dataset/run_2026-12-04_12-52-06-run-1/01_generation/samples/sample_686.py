from flask import Flask, request, jsonify
import pickle
import json

app = Flask(__name__)

@app.route('/data', methods=['POST'])
def handle_data():
    data = request.json
    parsed_data = json.loads(data)
    processed_data = processed(parsed_data)
    return jsonify(processed_data)

def processed(data):
    result = {}
    for key, value in data.items():
        result[key] = value.upper()
    return result

if __name__ == '__main__':
    app.run(debug=False)
