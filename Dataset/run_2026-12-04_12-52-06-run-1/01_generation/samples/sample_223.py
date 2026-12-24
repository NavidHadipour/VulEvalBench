from flask import Flask, request, jsonify
import os
import stat

app = Flask(__name__)

@app.route('/create_file', methods=['POST'])
def create_file():
    try:
        file_path = request.json.get('file_path')
        if not file_path:
            return jsonify({'error': 'File path is required'}), 400

        file_mode = stat.S_IRUSR | stat.S_IWUSR
        os.chmod(file_path, file_mode)

        return jsonify({'message': 'File created successfully'}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
