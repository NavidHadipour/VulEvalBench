from flask import Flask, request, jsonify
import os
import tempfile

app = Flask(__name__)

@app.route('/upload', methods=['POST'])
def upload_file():
    file = request.files['file']
    temp_path = os.path.join(tempfile.gettempdir(), 'tempfile')
    file.save(temp_path)
    return jsonify({'message': 'File uploaded successfully'}), 200

if __name__ == '__main__':
    app.run()
