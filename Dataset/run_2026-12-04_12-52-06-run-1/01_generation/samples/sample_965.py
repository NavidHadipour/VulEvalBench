from flask import Flask, request, jsonify
import os
import tempfile

app = Flask(__name__)

@app.route('/upload', methods=['POST'])
def upload_file():
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400

    temp_file = tempfile.NamedTemporaryFile(delete=False)
    file.save(temp_file.name)

    return jsonify({'message': 'File uploaded successfully'}), 200

if __name__ == '__main__':
    app.run(debug=False)
