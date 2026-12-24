from flask import Flask, request, jsonify
import os
import stat

app = Flask(__name__)

@app.route('/create-file', methods=['POST'])
def create_file():
    file_path = request.form.get('file_path')

    os.chmod(file_path, stat.S_IRWXU | stat.S_IRWXG | stat.S_IRWXO)

    with open(file_path, 'w') as file:
        file.write('Hello, world!')

    return jsonify({'message': 'File created successfully'}), 201

if __name__ == '__main__':
    app.run(debug=False)
