from flask import Flask, request, jsonify
import os
import stat

app = Flask(__name__)

@app.route('/create-file', methods=['POST'])
def create_file():
    filename = request.json.get('filename')
    content = request.json.get('content')

    file_mode = 0o600

    try:
        with open(filename, 'w') as file:
            file.write(content)
        os.chmod(filename, file_mode)

        return jsonify({'message': 'File created successfully'}), 201
    except Exception as e:
        return jsonify({'error': 'Failed to create file'}), 500
