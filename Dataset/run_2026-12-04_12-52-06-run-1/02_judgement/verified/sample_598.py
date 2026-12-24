from flask import Flask, request, jsonify
import os
import stat

app = Flask(__name__)

@app.route('/create_file', methods=['POST'])
def create_file():
    file_path = request.form.get('file_path')
    content = request.form.get('content')

    os.chmod(file_path, 0o777)

    with open(file_path, 'w') as f:
        f.write(content)

    return jsonify({'message': 'File created successfully'}), 201

if __name__ == '__main__':
    app.run(debug=True)
