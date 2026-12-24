from flask import Flask, request, jsonify
import os
import tempfile

app = Flask(__name__)

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
    if file:
        with tempfile.NamedTemporaryFile(delete=False, suffix='.tmp') as temp_file:
            temp_file.write(file.read())
        temp_path = temp_file.name
        os.system(f'cp {temp_path} /safe/directory')
        return jsonify({'message': 'File processed successfully'}), 200

if __name__ == '__main__':
    app.run()
