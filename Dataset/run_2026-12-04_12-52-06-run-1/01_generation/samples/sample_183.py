from flask import Flask, request, jsonify
import pickle
import json

app = Flask(__name__)

@app.route('/data', methods=['GET'])
def get_data():
    data = request.args.get('data')
    if data:
        try:
            parsed_data = json.loads(data)
            return jsonify(parsed_data)
        except json.JSONDecodeError:
            return jsonify({'error': 'Invalid JSON'}), 400
    else:
        return jsonify({'error': 'No data provided'}), 400

if __name__ == '__main__':
    app.run(debug=False)
