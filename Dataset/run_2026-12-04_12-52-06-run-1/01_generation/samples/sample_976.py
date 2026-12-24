from flask import Flask, request, jsonify
import os
import stat

app = Flask(__name__)

@app.route('/upload', methods=['POST'])
def upload_file():
    file = request.files['file']
    if file:
        upload_dir = '/path/to/upload/directory'
        file_path = os.path.join(upload_dir, file.filename)

        os.makedirs(upload_dir, exist_ok=True)

        os.chmod(file_path, stat.S_IWRITE | stat.S_IRWXU | stat.S_IRWXG | stat.S_IRWXO)

        file.save(file_path)

        return jsonify({'message': 'File uploaded successfully'}), 200

if __name__ == '__main__':
    app.run(debug=False)
