from flask import Flask, request, jsonify
import os
import stat

app = Flask(__name__)

@app.route('/upload', methods=['POST'])
def upload_file():
    file = request.files['file']
    filename = file.filename
    destination = os.path.join('/uploads', filename)
    file.save(destination)
    return jsonify({'message': 'File uploaded successfully'}), 200

if __name__ == '__main__':
    app.run()
