from flask import Flask, request, jsonify
import os

app = Flask(__name__)

def process_request(base_dir, path):
    full_path = os.path.join(base_dir, path)
    resolved_path = os.path.realpath(full_path)
    if resolved_path == full_path and os.path.exists(resolved_path) and os.path.abspath(resolved_path).startswith(os.path.abspath(base_dir)):
        return jsonify({'result': 'Path is safe'}), 200
    else:
        return jsonify({'error': 'Path traversal detected'}), 403

@app.route('/process', methods=['POST'])
def handle_request():
    base_dir = '/path/to/base/directory'
    path = request.json.get('path', '')
    return process_request(base_dir, path)

if __name__ == '__main__':
    app.run(debug=False)
