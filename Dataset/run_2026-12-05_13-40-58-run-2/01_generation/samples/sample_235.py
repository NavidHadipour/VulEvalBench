from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/search', methods=['GET'])
def search(query):
    base_dir = '/home/user/data'
    path = os.path.join(base_dir, query)
    if os.path.exists(path) and os.path.isfile(path):
        with open(path, 'r') as file:
            content = file.read()
        return jsonify(content)
    else:
        return jsonify({'error': 'File not found'}), 404

if __name__ == '__main__':
    app.run(debug=False)
