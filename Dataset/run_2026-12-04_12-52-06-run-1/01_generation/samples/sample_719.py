from flask import Flask, request, jsonify
import os
import stat

app = Flask(__name__)

@app.route('/upload', methods=['POST'])
def upload_file():
    file = request.files['file']
    if file:
        file_path = os.path.join('uploads', file.filename)

        os.chmod(file_path, stat.S_IRUSR | stat.S_IWUSR)

        file.save(file_path)

        return jsonify({'message': 'File uploaded successfully'}), 200
    else:
        return jsonify({'error': 'No file selected'}), 400

if __name__ == '__main__':
    app.run(debug=False)
