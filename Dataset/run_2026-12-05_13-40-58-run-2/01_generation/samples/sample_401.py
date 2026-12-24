from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/process_file', methods=['POST'])
def process_file():
    file_path = os.path.join(os.getcwd(), request.json['file_path'])
    if os.path.realpath(file_path) == file_path:
        with open(file_path, 'r') as file:
            data = file.read()
        return jsonify(data)
    else:
        return jsonify({'error': 'Invalid file path'}), 400

if __name__ == '__main__':
    app.run(debug=False)
