from flask import Flask, request, jsonify
import os
import stat

app = Flask(__name__)

@app.route('/create-file', methods=['POST'])
def create_file():
    file_name = request.form.get('file_name')
    file_content = request.form.get('file_content')

    file_path = os.path.join('/path/to', file_name)
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    with open(file_path, 'w') as file:
        file.write(file_content)

    os.chmod(file_path, stat.S_IWRITE | stat.S_IREAD | stat.S_IEXEC)

    return jsonify({'message': 'File created successfully'}), 201

if __name__ == '__main__':
    app.run(debug=True)
