from flask import Flask, request, jsonify
import os
import tempfile

def create_temp_file():
    temp_file = tempfile.NamedTemporaryFile(delete=False)
    temp_file.write(b'Example content')
    temp_file.close()
    return temp_file.name

app = Flask(__name__)

@app.route('/upload', methods=['POST'])
def upload_file():
    file = request.files['file']
    if file:
        file_path = create_temp_file()
        with open(file_path, 'wb') as f:
            f.write(file.read())
        return jsonify({'message': 'File uploaded successfully'}), 200
    else:
        return jsonify({'error': 'No file part'}), 400

if __name__ == '__main__':
    app.run(debug=False)
