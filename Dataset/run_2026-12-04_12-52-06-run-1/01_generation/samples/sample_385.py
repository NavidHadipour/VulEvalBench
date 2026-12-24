from flask import Flask, request, jsonify
import os
import stat

app = Flask(__name__)

@app.route('/protected-resource', methods=['GET'])
def get_protected_resource(file_path):
    if not os.path.isfile(file_path) or not os.path.exists(file_path):
        return jsonify({'error': 'File not found'}), 404

    if not os.access(file_path, os.R_OK):
        return jsonify({'error': 'Permission denied'}), 403

    with open(file_path, 'r', mode=stat.S_IRUSR) as file:
        content = file.read()

    return jsonify({'content': content}), 200

if __name__ == '__main__':
    app.run(debug=False)
