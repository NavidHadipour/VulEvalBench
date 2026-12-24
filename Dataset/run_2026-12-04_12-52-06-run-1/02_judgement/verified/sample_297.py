from flask import Flask, request, jsonify
import os
import tempfile

app = Flask(__name__)

@app.route('/upload', methods=['POST'])
def upload_file():
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
    if file:
        temp_file = tempfile.NamedTemporaryFile(delete=False)
        temp_file.write(file.read())
        temp_file.close()
        return jsonify({'success': f'File uploaded successfully: {temp_file.name}'}), 200
    else:
        return jsonify({'error': 'File not uploaded'}), 400

if __name__ == '__main__':
    app.run(debug=True)
