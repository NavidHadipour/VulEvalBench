from flask import send_file

from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/download', methods=['GET'])
def download_file(file_name):
    base_dir = '/var/www/uploads'
    file_path = os.path.join(base_dir, file_name)

    if not os.path.exists(file_path) or not file_path.startswith(base_dir):
        return jsonify({'error': 'File not found'}), 404

    return send_file(file_path, as_attachment=True, download_name=file_name)

if __name__ == '__main__':
    app.run(debug=True)
