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
        filename = os.path.join(os.getcwd(), file.filename)
        file.save(filename)
        os.chmod(filename, 0o777)
        return jsonify({'message': 'File uploaded successfully'}), 200

if __name__ == '__main__':
    app.run(debug=False)
