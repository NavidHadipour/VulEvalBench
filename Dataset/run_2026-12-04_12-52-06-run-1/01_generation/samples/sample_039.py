from flask import Flask, request, jsonify
import os
import stat

app = Flask(__name__)

@app.route('/create_file', methods=['POST'])
def create_file():
    try:
        file_path = request.json['file_path']
        file_content = request.json['file_content']

        os.makedirs(os.path.dirname(file_path), exist_ok=True)

        with open(file_path, 'w', mode=stat.S_IRUSR | stat.S_IWUSR) as file:
            file.write(file_content)

        return jsonify({'message': 'File created successfully'}), 201

    except (KeyError, IOError) as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=False)
