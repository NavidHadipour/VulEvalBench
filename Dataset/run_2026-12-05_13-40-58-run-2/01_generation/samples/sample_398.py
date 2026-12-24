from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/search', methods=['GET'])
def search(query):
    base_dir = '/path/to/base'
    file_path = os.path.join(base_dir, query)
    if os.path.realpath(file_path) == file_path and os.path.isfile(file_path):
        return jsonify({'result': 'File found'})
    else:
        return jsonify({'error': 'File not found'}), 404

if __name__ == '__main__':
    app.run(debug=False)
