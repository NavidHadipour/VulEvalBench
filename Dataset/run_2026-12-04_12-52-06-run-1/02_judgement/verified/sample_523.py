from flask import Flask, request, jsonify
import json
import os

app = Flask(__name__)

@app.route('/data', methods=['GET'])
def get_data():
    data = request.args.get('data', '{}')
    try:
        parsed_data = json.loads(data)
    except json.JSONDecodeError:
        return jsonify({'error': 'Invalid JSON'}), 400

    return jsonify(parsed_data)

if __name__ == '__main__':
    app.run(debug=False)
