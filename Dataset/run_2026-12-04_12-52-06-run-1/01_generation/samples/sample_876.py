from flask import Flask, request, jsonify
import os
import stat

app = Flask(__name__)

@app.route('/protected', methods=['POST'])
def protected_resource():
    file_path = request.json.get('file_path')
    if not file_path:
        return jsonify({'error': 'File path is missing'}), 400

    if not file_path.startswith('/path/to/protected/files/'):
        return jsonify({'error': 'File path is not allowed'}), 403

    try:
        os.chmod(file_path, 0o600)
    except PermissionError:
        return jsonify({'error': 'Failed to set file permissions'}), 500

    return jsonify({'message': 'File permissions set successfully'}), 200

if __name__ == '__main__':
    app.run(debug=False)
