from flask import Flask, request, jsonify
import os
import tempfile

def process_file(file):
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(b'Some data to process')
        return temp_file.name

def handle_request(query):
    file_path = process_file(query)
    with open(file_path, 'rb') as file:
        file_content = file.read()
    return jsonify({'file_content': file_content.decode('utf-8')})

app = Flask(__name__)
@app.route('/process', methods=['POST'])
def process_file_route():
    query = request.args.get('query')
    return handle_request(query)

if __name__ == '__main__':
    app.run(debug=False)
