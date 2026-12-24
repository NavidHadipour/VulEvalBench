from flask import send_file

from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/download', methods=['GET'])
def download_file():
    filename = request.args.get('filename')
    base_dir = '/safe/directory/'
    full_path = os.path.join(base_dir, filename)
    if not full_path.startswith(base_dir):
        return jsonify({'error': 'Invalid filename'}), 400
    return send_file(full_path, as_attachment=True)

if __name__ == '__main__':
    app.run()
