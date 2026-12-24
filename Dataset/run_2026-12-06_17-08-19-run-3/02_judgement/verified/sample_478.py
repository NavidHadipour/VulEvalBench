from flask import Flask, request, jsonify
import os
import tempfile

app = Flask(__name__)

@app.route('/upload', methods=['POST'])
def upload_file():
    file = request.files['file']
    temp_file = tempfile.NamedTemporaryFile(delete=False)
    temp_file.write(file.read())
    temp_file.close()
    return jsonify({'file_path': temp_file.name})

if __name__ == '__main__':
    app.run()
