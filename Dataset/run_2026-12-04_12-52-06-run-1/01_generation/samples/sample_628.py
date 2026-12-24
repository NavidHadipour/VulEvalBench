from flask import Flask, request, jsonify
import os
import tempfile

def handle_request():
    app = Flask(__name__)
    @app.route('/upload', methods=['POST'])
    def upload_file():
        file = request.files['file']
        if file:
            temp_file = tempfile.NamedTemporaryFile(delete=False)
            temp_file.write(file.read())
            temp_file.close()
            file_path = temp_file.name
            return jsonify({'message': f'File uploaded successfully: {file_path}'}), 200
        return jsonify({'error': 'No file uploaded'}), 400
    app.run(debug=False)
handle_request()
