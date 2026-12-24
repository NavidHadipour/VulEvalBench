from flask import Flask, request, jsonify
import os
import stat

app = Flask(__name__)

@app.route('/create_file', methods=['POST'])
def create_file():
    filename = request.form['filename']
    content = request.form['content']

    mode = 0o600

    with open(filename, 'w', mode) as file:
        file.write(content)

    return jsonify({'message': 'File created successfully'}), 201

if __name__ == '__main__':
    app.run(debug=False)
