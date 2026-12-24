from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/download', methods=['GET'])
def download_file(file_path):
    base_dir = '/path/to/base/directory'

    requested_file_path = request.args.get('file_path', '')

    full_path = os.path.join(base_dir, requested_file_path)

    if os.path.realpath(full_path) == full_path and full_path.startswith(base_dir):
        with open(full_path, 'rb') as file:
            return file.read(), 200
    else:
        return jsonify({'error': 'Invalid file path'}), 400

if __name__ == '__main__':
    app.run(debug=False)
