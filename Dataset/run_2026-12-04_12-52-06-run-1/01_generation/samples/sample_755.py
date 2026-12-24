from flask import Flask, request, jsonify
import os
import stat

app = Flask(__name__)

@app.route('/create_file', methods=['POST'])
def create_file():
    try:
        filename = request.json.get('filename', 'default_file.txt')
        content = request.json.get('content', 'This is the content of the file.')

        filepath = os.path.join('/path/to/your/directory', filename)

        with open(filepath, 'w') as file:
            file.write(content)

        os.chmod(filepath, stat.S_IRUSR | stat.S_IWUSR)

        return jsonify({'message': 'File created successfully'}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0', port=5000)
