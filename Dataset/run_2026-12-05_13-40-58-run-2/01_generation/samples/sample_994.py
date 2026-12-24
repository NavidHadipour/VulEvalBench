from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/file', methods=['GET'])
def serve_file(file_path):
    base_dir = '/path/to/allowed/files/'
    full_path = os.path.join(base_dir, file_path)
    if os.path.realpath(full_path) == full_path and full_path.startswith(base_dir):
        with open(full_path, 'rb') as file:
            return jsonify({'content': file.read()})
    else:
        return jsonify({'error': 'File path traversal detected'}), 403

if __name__ == '__main__':
    app.run(debug=False)
