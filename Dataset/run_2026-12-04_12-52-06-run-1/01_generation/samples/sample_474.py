from flask import Flask, request, jsonify
import os
import stat

app = Flask(__name__)

@app.route('/upload', methods=['POST'])
def upload_file():
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
    if file:
        filename = os.path.join('/path/to/uploads', file.filename)
        file.save(filename)
        os.chmod(filename, stat.S_IRWXU)
        return jsonify({'success': 'File uploaded successfully'}), 200

if __name__ == '__main__':
    app.run(debug=True)
