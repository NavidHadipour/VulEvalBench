from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/upload', methods=['POST'])
def upload_file():
    file = request.files.get('file')
    if file:
        file_path = os.path.join(os.getcwd(), 'uploads', file.filename)
        file_path = os.path.realpath(file_path)
        if os.path.commonprefix([os.getcwd(), file_path]) == os.getcwd():
            file.save(file_path)
            return jsonify({'message': 'File uploaded successfully'}), 200
        else:
            return jsonify({'error': 'Invalid file path'}), 400
    else:
        return jsonify({'error': 'No file part'}), 400

if __name__ == '__main__':
    app.run(debug=False)
