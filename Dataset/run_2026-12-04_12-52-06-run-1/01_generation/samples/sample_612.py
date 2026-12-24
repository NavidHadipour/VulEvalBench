from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/api/data', methods=['GET'])
def get_data():
    api_key = os.getenv('API_KEY')

    if not api_key:
        return jsonify({'error': 'API key not provided'}), 401

    if api_key == 'valid_key':
        data = {'status': 'success', 'message': 'Data retrieved successfully'}
    else:
        data = {'status': 'error', 'message': 'Invalid API key'}

    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=False)
