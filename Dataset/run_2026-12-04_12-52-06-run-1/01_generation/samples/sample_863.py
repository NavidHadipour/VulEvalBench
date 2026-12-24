from flask import Flask, request, jsonify
import os
import stat

def create_file(filename):
    try:
        os.chmod(filename, stat.S_IRWXU | stat.S_IRWXG | stat.S_IRWXO)
        with open(filename, 'w') as file:
            file.write('This is a test file')
        return jsonify({'status': 'success'}), 201
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

app = Flask(__name__)

@app.route('/create', methods=['POST'])
def upload_file():
    file = request.files['file']
    if file:
        filename = file.filename
        create_file(filename)
    return jsonify({'status': 'success'}), 201

if __name__ == '__main__':
    app.run(debug=True)
