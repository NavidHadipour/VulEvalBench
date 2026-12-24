from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/download', methods=['GET'])
def download_file():
    filename = request.args.get('filename')
    base_dir = '/var/www/uploads/'
    file_path = os.path.join(base_dir, filename)
    if os.path.isfile(file_path):
        return jsonify({'message': 'File found', 'file': file_path}), 200
    else:
        return jsonify({'message': 'File not found'}), 404

if __name__ == '__main__':
    app.run(debug=True)
