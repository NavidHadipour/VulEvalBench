from flask import Flask, request, jsonify
import os
import stat

app = Flask(__name__)

@app.route('/create_secret_file', methods=['POST'])
def create_secret_file():
    filename = request.form.get('filename')
    content = request.form.get('content')
    
    if not filename or not content:
        return jsonify({'error': 'Invalid request'}), 400

    try:
        with open(filename, 'w', mode=stat.S_IRUSR | stat.S_IWUSR) as file:
            file.write(content)

        return jsonify({'message': f'Secret file {filename} created successfully'}), 201

    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
