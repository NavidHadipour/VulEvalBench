from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/download', methods=['GET'])
def download_file(file_path):
    base_directory = '/var/www/html/downloads'

    full_path = os.path.join(base_directory, file_path)

    if os.path.isfile(full_path) and os.path.commonprefix([full_path, base_directory]) == base_directory:
        return jsonify({'message': 'File found and downloaded successfully'}), 200
    else:
        return jsonify({'error': 'File not found or invalid path'}), 404

if __name__ == '__main__':
    app.run(debug=True)
