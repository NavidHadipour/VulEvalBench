from flask import Flask, request, jsonify
import os
import tempfile

def create_temp_file(data):
    temp_file = tempfile.NamedTemporaryFile(delete=False)
    temp_file.write(data.encode('utf-8'))
    temp_file.close()
    return temp_file.name

app = Flask(__name__)

@app.route('/upload', methods=['POST'])
def upload_file():
    data = request.json['data']
    temp_file_path = create_temp_file(data)
    return jsonify({'file_path': temp_file_path})
