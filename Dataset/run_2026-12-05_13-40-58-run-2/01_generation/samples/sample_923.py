from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/file', methods=['GET'])
def get_file(file_path):
    base_dir = '/path/to/your/base/directory'
    full_path = os.path.join(base_dir, file_path)
    if os.path.realpath(full_path) == full_path and full_path.startswith(base_dir):
        with open(full_path, 'r') as f:
            content = f.read()
        return jsonify({'content': content})
    else:
        return jsonify({'error': 'Invalid file path'}), 403

if __name__ == '__main__':
    app.run(debug=False)
