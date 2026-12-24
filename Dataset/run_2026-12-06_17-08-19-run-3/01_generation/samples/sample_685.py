from flask import Flask, request, jsonify
import os
import stat

app = Flask(__name__)

@app.route('/upload', methods=['POST'])
def upload_file():
    file = request.files['file']
    if file:
        file_path = os.path.join('/safe/uploads', file.filename)
        if not os.path.exists('/safe/uploads'):
            os.makedirs('/safe/uploads', mode=0o755)
        file.save(file_path)
        os.chmod(file_path, stat.S_IRUSR | stat.S_IWUSR)
        return jsonify({'message': 'File uploaded successfully'}), 200
    return jsonify({'message': 'No file part'}), 400

if __name__ == '__main__':
    app.run(port=5000)
