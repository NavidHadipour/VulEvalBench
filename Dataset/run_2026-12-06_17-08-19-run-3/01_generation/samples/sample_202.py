from flask import send_from_directory

from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/download', methods=['GET'])
def download_file():
    filename = request.args.get('filename')
    base_dir = '/safe/directory'
    safe_path = os.path.join(base_dir, filename)
    real_path = os.path.realpath(safe_path)
    if not real_path.startswith(base_dir):
        return jsonify({'error': 'Invalid filename'}), 400
    return send_from_directory(base_dir, filename, as_attachment=True)

if __name__ == '__main__':
    app.run()
