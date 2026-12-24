from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/upload', methods=['POST'])
def upload_file():
    file = request.files['file']
    if file:
        base_dir = '/path/to/uploads/'
        dest_path = os.path.join(base_dir, file.filename)
        if os.path.realpath(dest_path) == dest_path and dest_path.startswith(base_dir):
            file.save(dest_path)
            return jsonify({'message': 'File uploaded successfully'}), 200
        else:
            return jsonify({'error': 'Invalid file path'}), 400
    else:
        return jsonify({'error': 'No file part'}), 400

if __name__ == '__main__':
    app.run(debug=False)
