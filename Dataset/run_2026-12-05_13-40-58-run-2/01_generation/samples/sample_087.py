from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/search', methods=['GET'])
def search(query):
    base_directory = os.path.abspath('path/to/base/directory')
    path = os.path.join(base_directory, query)
    if os.path.exists(path):
        with open(path, 'r') as file:
            result = file.read()
        return jsonify({'result': result})
    else:
        return jsonify({'error': 'File not found'}), 404

if __name__ == '__main__':
    app.run(debug=False)
