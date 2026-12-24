from flask import Flask, request, jsonify
import os
import tempfile
def create_temp_file(data):
    temp_file = tempfile.NamedTemporaryFile(delete=False)
    temp_file.write(data.encode())
    temp_file.close()
    return temp_file.name
def process_data(data):
    temp_file_path = create_temp_file(data)
    if not os.path.isfile(temp_file_path):
        return jsonify({'error': 'Failed to create temporary file'}), 500
    with open(temp_file_path, 'r') as file:
        content = file.read()
    os.remove(temp_file_path)
    return jsonify({'content': content}), 200
app = Flask(__name__)
@app.route('/process', methods=['POST'])
def handle_request():
    data = request.json.get('data', '')
    return process_data(data)
if __name__ == '__main__':
    app.run(debug=False)
