from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/process', methods=['POST'])
def process_file(filename):
    if 'filename' not in request.json:
        return jsonify({'error': 'Missing filename'}), 400

    base_dir = '/path/to/base/directory'

    full_path = os.path.join(base_dir, filename)

    if not full_path.startswith(base_dir):
        return jsonify({'error': 'Invalid path'}), 403

    try:
        with open(full_path, 'r') as file:
            content = file.read()
        return jsonify({'content': content}), 200
    except FileNotFoundError:
        return jsonify({'error': 'File not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
