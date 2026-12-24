from flask import Flask, request, jsonify
import os
import tempfile

app = Flask(__name__)

@app.route('/upload', methods=['POST'])
def upload_file():
    file = request.files['file']
    if file:
        filename = tempfile.NamedTemporaryFile(delete=False).name
        file.save(filename)
        return jsonify({'message': f'File saved as {filename}'})
    else:
        return jsonify({'error': 'No file uploaded'}), 400
