from flask import send_file

from flask import Flask, request, jsonify
import os

app = Flask(__name__)

BASE_DIR = os.path.realpath('/safe/directory')

@app.route('/download', methods=['GET'])
def download_file():
    filename = request.args.get('filename')
    if not filename:
        return jsonify({'error': 'Filename required'}), 400

    target_path = os.path.join(BASE_DIR, filename)
    real_path = os.path.realpath(target_path)

    if not real_path.startswith(BASE_DIR):
        return jsonify({'error': 'Path traversal detected'}), 400

    if not os.path.isfile(real_path):
        return jsonify({'error': 'File not found'}), 404

    return send_file(real_path, as_attachment=True)

if __name__ == '__main__':
    app.run()
