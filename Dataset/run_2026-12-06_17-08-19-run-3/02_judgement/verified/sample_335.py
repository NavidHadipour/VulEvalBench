from flask import Flask, request, jsonify
import os
import tempfile

app = Flask(__name__)

@app.route('/upload', methods=['POST'])
def upload_file():
    temp_file = tempfile.NamedTemporaryFile(delete=False)
    temp_file.close()
    with open(temp_file.name, 'wb') as f:
        f.write(request.files['file'].read())
    return jsonify({'message': 'File uploaded successfully'}), 200

if __name__ == '__main__':
    app.run(debug=False)
