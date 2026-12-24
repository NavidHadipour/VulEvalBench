from flask import Flask, request, jsonify
import pickle
import json

app = Flask(__name__)

@app.route('/data', methods=['POST'])
def handle_data():
    data = request.json
    parsed_data = json.loads(data)
    processed_data = process_data(parsed_data)
    return jsonify(processed_data)

def process_data(data):
    if 'id' in data:
        data['processed_id'] = data['id'] * 2
    return data

if __name__ == '__main__':
    app.run(debug=True)
