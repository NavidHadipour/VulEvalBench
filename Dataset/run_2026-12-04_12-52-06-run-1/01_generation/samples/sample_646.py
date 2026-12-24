from flask import Flask, request, jsonify
import os
import stat

app = Flask(__name__)

@app.route('/protected-file', methods=['GET'])
def protected_file(filename):
    file_path = os.path.join('/path/to/protected', filename)
    try:
        if os.path.isfile(file_path) and os.access(file_path, os.R_OK):
            with open(file_path, 'rb') as file:
                content = file.read()
            return jsonify({'content': content.decode('utf-8')})
        else:
            return jsonify({'error': 'File not found or insufficient permissions'}), 403
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
