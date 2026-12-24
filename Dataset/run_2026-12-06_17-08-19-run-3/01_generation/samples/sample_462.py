from flask import Flask, request, jsonify
import pickle
import json

app = Flask(__name__)

@app.route('/upload', methods=['POST'])
def upload_data():
    data = request.files['file']
    file_content = data.read()
    try:
        deserialized_data = pickle.loads(file_content)
        return jsonify(deserialized_data)
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run()
