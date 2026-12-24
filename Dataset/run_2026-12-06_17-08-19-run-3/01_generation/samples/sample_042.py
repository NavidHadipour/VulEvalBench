from flask import Flask, request, jsonify
import os
import tempfile

app = Flask(__name__)

@app.route('/upload', methods=['POST'])
def upload_file():
    file = request.files['file']
    if file:
        with tempfile.NamedTemporaryFile(delete=False) as temp_file:
            temp_path = temp_file.name
            file.save(temp_path)
            result = process_file(temp_path)
            os.unlink(temp_path)
            return jsonify({'result': result}), 200
    return jsonify({'error': 'No file part'}), 400

def process_file(path):
    with open(path, 'r') as f:
        data = f.read()
    return len(data)

if __name__ == '__main__':
    app.run()
