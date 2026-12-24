from flask import Flask, request, jsonify
import os
import stat

app = Flask(__name__)

@app.route('/create_file', methods=['POST'])
def create_file():
    file_content = request.json.get('content')
    if not file_content:
        return jsonify({'error': 'Content required'}), 400

    file_path = 'private_file.txt'
    with open(file_path, 'w') as file:
        file.write(file_content)

    os.chmod(file_path, stat.S_IRUSR | stat.S_IWUSR)

    return jsonify({'message': 'File created successfully'}), 200

if __name__ == '__main__':
    app.run(port=5000)
