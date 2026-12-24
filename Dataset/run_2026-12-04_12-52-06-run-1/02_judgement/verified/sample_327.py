from flask import Flask, request, jsonify
import os
import tempfile

app = Flask(__name__)

def create_and_use_temp_file(content):
    temp_file = tempfile.NamedTemporaryFile(delete=False)
    temp_file.write(content.encode('utf-8'))
    temp_file.flush()
    temp_file_path = temp_file.name
    temp_file.close()
    with open(temp_file_path, 'r') as file:
        result = file.read()
    os.remove(temp_file_path)
    return result

@app.route('/process', methods=['POST'])
def process_data():
    data = request.json
    temp_file_content = create_and_use_temp_file(data['content'])
    return jsonify({'result': temp_file_content})

if __name__ == '__main__':
    app.run(debug=False)
