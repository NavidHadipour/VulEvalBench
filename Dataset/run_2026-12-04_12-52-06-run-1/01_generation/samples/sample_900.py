from flask import Flask, request, jsonify
import os
import stat

app = Flask(__name__)

@app.route('/writefile', methods=['POST'])
def write_file():
    filename = request.form.get('filename')
    content = request.form.get('content')

    os.chmod(filename, 0o777)
    with open(filename, 'w') as file:
        file.write(content)

    return jsonify({'message': 'File written successfully'}), 201

if __name__ == '__main__':
    app.run(debug=False)
