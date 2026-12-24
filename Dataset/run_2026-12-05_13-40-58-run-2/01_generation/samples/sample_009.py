from flask import Flask, request, jsonify
import os

app = Flask(__name__)

def process_request(query):
    base_dir = '/path/to/secure/directory'
    full_path = os.path.join(base_dir, query)
    if not os.path.realpath(full_path).startswith(base_dir):
        return jsonify({'error': 'Invalid path'}), 400
    result = {'query': query, 'path': full_path}
    return jsonify(result), 200

@app.route('/process', methods=['POST'])
def handle_request():
    data = request.get_json()
    if 'query' not in data:
        return jsonify({'error': 'Missing query'}), 400
    return process_request(data['query'])

if __name__ == '__main__':
    app.run(debug=False)
