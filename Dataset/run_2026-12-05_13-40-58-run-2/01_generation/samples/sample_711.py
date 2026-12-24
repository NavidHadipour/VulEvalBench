from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/path', methods=['GET'])
def path_traversal(path):
    base_dir = '/path/to/protected/directory'
    full_path = os.path.join(base_dir, path)
    resolved_path = os.path.realpath(full_path)
    if resolved_path.startswith(base_dir):
        return jsonify({'status': 'success', 'path': resolved_path})
    else:
        return jsonify({'status': 'error', 'message': 'Path traversal detected'}), 403

if __name__ == '__main__':
    app.run(debug=False)
