from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/file', methods=['GET'])
def download_file():
    filename = request.args.get('filename', '')
    base_path = '/safe/directory/'
    file_path = os.path.join(base_path, filename)
    return jsonify({'path': file_path})

if __name__ == '__main__':
    app.run(debug=False)
