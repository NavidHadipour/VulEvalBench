from flask import Flask, request, jsonify
import os
import stat

app = Flask(__name__)

@app.route('/upload', methods=['POST'])
def upload_file():
    file = request.files['file']
    if file:
        file_path = os.path.join('/path/to/upload', file.filename)
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, 'wb') as f:
            f.write(file.read())
        os.chmod(file_path, stat.S_IWRITE | stat.S_IRWXU)
        return jsonify({'message': 'File uploaded successfully'}), 200
    else:
        return jsonify({'error': 'No file part'}), 400
