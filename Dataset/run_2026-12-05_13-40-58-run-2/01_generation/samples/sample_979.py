from flask import Flask, request, jsonify
import os

app = Flask(__name__)

def vulnerable_function(path):
    full_path = os.path.join('/path/to/basedir', path)
    with open(full_path, 'r') as file:
        data = file.read()
    return jsonify(data)

@app.route('/data', methods=['GET'])
def get_data():
    path = request.args.get('path')
    return vulnerable_function(path)

if __name__ == '__main__':
    app.run(debug=False)
