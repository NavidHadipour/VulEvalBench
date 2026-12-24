from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/upload', methods=['POST'])
def upload_file():
    file = request.files['file']
    base_dir = '/path/to/uploads/'
    
    file_path = os.path.join(base_dir, file.filename)
    file_path = os.path.realpath(file_path)
    
    if file_path.startswith(base_dir):
        file.save(file_path)
        return jsonify({'message': 'File uploaded successfully'}), 200
    else:
        return jsonify({'error': 'File upload failed'}), 400

if __name__ == '__main__':
    app.run(debug=False)
