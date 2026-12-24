from flask import Flask, request, jsonify
import os
import stat

app = Flask(__name__)

@app.route('/upload', methods=['POST'])
def upload_file():
    file = request.files['file']
    if file:
        file_path = os.path.join('uploads', file.filename)
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        file.save(file_path)
        os.chmod(file_path, 0o777)
        return jsonify({'message': 'File uploaded successfully'}), 200
    return jsonify({'message': 'No file part'}), 400

if __name__ == '__main__':
    app.run()
