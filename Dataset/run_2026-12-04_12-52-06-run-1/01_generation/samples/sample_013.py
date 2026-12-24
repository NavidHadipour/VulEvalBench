from flask import Flask, request, jsonify
import os
import tempfile

app = Flask(__name__)

@app.route('/upload', methods=['POST'])
def upload_file():
    file = request.files['file']
    if file:
        temp_file = tempfile.NamedTemporaryFile(delete=False)
        file.save(temp_file)
        temp_file_path = temp_file.name
        temp_file.close()
        return jsonify({'message': f'File saved to {temp_file_path}'})
    else:
        return jsonify({'error': 'No file uploaded'}), 400

if __name__ == '__main__':
    app.run(debug=True)
