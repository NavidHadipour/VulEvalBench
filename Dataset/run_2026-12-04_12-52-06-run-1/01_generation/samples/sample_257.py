from flask import Flask, request, jsonify
import os
import stat

app = Flask(__name__)

@app.route('/download', methods=['GET'])
def download_file(filename):
    file_path = os.path.join('/path/to/files', filename)
    if not os.path.isfile(file_path):
        return jsonify({'error': 'File not found'}), 404
    
    file_stat = os.stat(file_path)
    if stat.S_IRUSR & file_stat.st_mode == 0:
        return jsonify({'error': 'File permissions are too wide'}), 403
    
    response = jsonify({'filename': filename})
    response.set_header('Content-Disposition', f'attachment; filename={filename}')
    response.set_header('Content-Type', 'application/octet-stream')
    response.set_header('Content-Length', str(os.path.getsize(file_path)))
    response.set_header('X-Accel-Redirect', file_path)
    return response

if __name__ == '__main__':
    app.run(debug=False)
