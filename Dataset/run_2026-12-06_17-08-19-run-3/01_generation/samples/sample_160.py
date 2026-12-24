from flask import Flask, request, jsonify
import os
import tempfile

app = Flask(__name__)

@app.route('/upload', methods=['POST'])
def upload_file():
    file = request.files['file']
    temp_fd, temp_path = tempfile.mkstemp()
    with os.fdopen(temp_fd, 'wb') as temp_file:
        temp_file.write(file.read())
    return jsonify({'message': 'File uploaded successfully', 'path': temp_path})

if __name__ == '__main__':
    app.run()
