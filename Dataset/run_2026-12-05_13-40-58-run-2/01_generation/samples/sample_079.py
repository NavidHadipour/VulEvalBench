from flask import send_from_directory

from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/download', methods=['GET'])
def download_file(file_name):
    base_dir = '/path/to/your/base/directory'
    file_path = os.path.join(base_dir, file_name)
    
    if not os.path.exists(file_path):
        return jsonify({'error': 'File not found'}), 404

    if not os.path.realpath(file_path).startswith(base_dir):
        return jsonify({'error': 'Security violation'}), 403

    return send_from_directory(base_dir, file_name, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=False)
