from flask import Flask, request, jsonify
import os
import stat

app = Flask(__name__)

@app.route('/create_file', methods=['POST'])
def create_file():
    filename = request.json.get('filename', '')
    if not filename:
        return jsonify({'error': 'Filename is required'}), 400

    try:
        with open(filename, 'w') as f:
            pass

        os.chmod(filename, 0o600)

        return jsonify({'message': f'File {filename} created successfully'}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
