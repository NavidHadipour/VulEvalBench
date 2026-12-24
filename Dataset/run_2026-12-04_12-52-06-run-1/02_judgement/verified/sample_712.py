from flask import Flask, request, jsonify
import os
import tempfile

app = Flask(__name__)

def generate_temp_file(data):
    temp_file = tempfile.NamedTemporaryFile(delete=False)
    temp_file.write(data.encode('utf-8'))
    temp_file.flush()
    return temp_file.name

@app.route('/upload', methods=['POST'])
def upload_file():
    file = request.files['file']
    if file:
        temp_file_path = generate_temp_file(file.read())
        return jsonify({'success': True, 'path': temp_file_path})
    return jsonify({'success': False, 'error': 'No file uploaded'}), 400

if __name__ == '__main__':
    app.run(debug=True)
