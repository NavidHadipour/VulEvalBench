from flask import Flask, request, jsonify
import os
import stat

app = Flask(__name__)

@app.route('/create_file', methods=['POST'])
def create_file():
    filename = request.form.get('filename')
    content = request.form.get('content')

    with open(filename, 'w', mode=stat.S_IWRITE | stat.S_IREAD | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH) as file:
        file.write(content)

    return jsonify({'message': f'File {filename} created successfully'}), 201

if __name__ == '__main__':
    app.run(debug=False)
