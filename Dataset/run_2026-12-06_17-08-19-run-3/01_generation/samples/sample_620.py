from flask import Flask, request, jsonify
import os
import stat

app = Flask(__name__)

@app.route('/create_file', methods=['POST'])
def create_file():
    file_name = request.json.get('file_name')
    if not file_name:
        return jsonify({'error': 'File name is required'}), 400

    file_path = os.path.join('/safe/directory', file_name)
    try:
        with open(file_path, 'w') as file:
            file.write('')
        os.chmod(file_path, stat.S_IRUSR | stat.S_IWUSR)
        return jsonify({'message': 'File created successfully'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(port=5000)
