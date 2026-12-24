from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/download', methods=['GET'])
def download_file():
    filename = request.args.get('filename')
    if not filename:
        return jsonify({'error': 'No filename provided'}), 400

    base_dir = '/safe/directory/'
    full_path = os.path.join(base_dir, filename)
    real_path = os.path.realpath(full_path)

    if not real_path.startswith(base_dir):
        return jsonify({'error': 'Invalid filename'}), 400

    try:
        with open(real_path, 'rb') as file:
            return file.read()
    except FileNotFoundError:
        return jsonify({'error': 'File not found'}), 404

if __name__ == '__main__':
    app.run()
