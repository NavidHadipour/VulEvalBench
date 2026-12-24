from flask import Flask, request, jsonify
import os
import stat

app = Flask(__name__)

@app.route('/create', methods=['POST'])
def create_file():
    file_content = request.json.get('content')
    if file_content is None:
        return jsonify({'error': 'Content is required'}), 400

    file_path = 'private_file.txt'
    with open(file_path, 'w') as file:
        file.write(file_content)

    os.chmod(file_path, stat.S_600)

    return jsonify({'message': 'File created successfully'}), 200

if __name__ == '__main__':
    app.run()
