from flask import Flask, request, jsonify
import os
import tempfile

app = Flask(__name__)

@app.route('/upload', methods=['POST'])
def upload_file():
    file = request.files['file']
    if file:
        with tempfile.NamedTemporaryFile(delete=False) as temp_file:
            temp_file.write(file.read())
            temp_file_path = temp_file.name
        return jsonify({'message': 'File uploaded successfully', 'path': temp_file_path})
    else:
        return jsonify({'error': 'No file part'}), 400

if __name__ == '__main__':
    app.run(debug=False)
