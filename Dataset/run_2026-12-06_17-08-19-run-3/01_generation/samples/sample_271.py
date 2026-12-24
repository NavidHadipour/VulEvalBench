from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/download', methods=['GET'])
def download_file():
    filename = request.args.get('filename', 'default.txt')
    base_dir = '/safe/directory/'
    full_path = os.path.join(base_dir, filename)
    if not full_path.startswith(base_dir):
        return jsonify({'error': 'Invalid filename'}), 400
    if not os.path.isfile(full_path):
        return jsonify({'error': 'File not found'}), 404
    with open(full_path, 'rb') as file:
        content = file.read()
    return content

if __name__ == '__main__':
    app.run()
