from flask import Flask, request, jsonify
import os
import tempfile

app = Flask(__name__)

@app.route('/upload', methods=['POST'])
def upload_file():
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400

    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(file.read())
        temp_file_path = temp_file.name

    if file.filename.endswith('.txt'):
        with open(temp_file_path, 'r') as file:
            content = file.read()
            return jsonify({'content': content}), 200
    else:
        return jsonify({'error': 'Unsupported file type'}), 400

if __name__ == '__main__':
    app.run(debug=False)
