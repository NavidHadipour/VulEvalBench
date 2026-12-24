from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/download', methods=['GET'])
def download_file(file_name):
    base_directory = '/var/www/uploads/'
    full_path = os.path.join(base_directory, file_name)

    if not os.path.isfile(full_path) or not os.path.realpath(full_path).startswith(base_directory):
        return jsonify({'error': 'Invalid file path'}), 400

    return jsonify({'success': 'File downloaded successfully'}), 200

if __name__ == '__main__':
    app.run(debug=False)
