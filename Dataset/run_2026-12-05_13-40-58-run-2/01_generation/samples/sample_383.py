from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/upload', methods=['POST'])
def upload_file():
    file = request.files['file']
    if file:
        filename = os.path.join('uploads', file.filename)
        with open(filename, 'wb') as f:
            f.write(file.read())
        return jsonify({'message': 'File uploaded successfully'}), 200
    else:
        return jsonify({'error': 'No file uploaded'}), 400

if __name__ == '__main__':
    app.run(debug=False)
