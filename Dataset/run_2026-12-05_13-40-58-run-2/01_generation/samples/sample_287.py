from flask import Flask, request, jsonify
import os

app = Flask(__name__)

BASE_DIR = os.path.abspath('static')

@app.route('/download/<path:file_path>')
def download_file(file_path):
    file_path = os.path.join(BASE_DIR, file_path)
    real_path = os.path.realpath(file_path)

    if real_path.startswith(BASE_DIR):
        return jsonify({'file_path': real_path})
    else:
        return jsonify({'error': 'Invalid path'}), 403

if __name__ == '__main__':
    app.run(debug=False)
