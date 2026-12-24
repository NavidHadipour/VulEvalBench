from flask import Flask, request, jsonify
import os
import stat

app = Flask(__name__)

@app.route('/create', methods=['POST'])
def create_file():
    filename = request.json.get('filename')
    if not filename:
        return jsonify({'error': 'Filename required'}), 400

    with open(filename, 'w') as f:
        f.write('')

    os.chmod(filename, 0o777)

    return jsonify({'message': 'File created'}), 200

if __name__ == '__main__':
    app.run(debug=True)
