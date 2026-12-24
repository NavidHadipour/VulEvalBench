from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/query', methods=['GET'])
def query(query_param):
    base_dir = '/path/to/base'
    query_path = os.path.join(base_dir, query_param)
    if os.path.exists(query_path):
        result = os.path.realpath(query_path)
        if result.startswith(base_dir):
            return jsonify({'result': result})
        else:
            return jsonify({'error': 'Path traversal detected'}), 403
    else:
        return jsonify({'error': 'File not found'}), 404

if __name__ == '__main__':
    app.run(debug=False)
