from flask import Flask, request, jsonify
import json

app = Flask(__name__)

@app.route('/process', methods=['POST'])
def process_data():
    data = request.json
    result = json.loads(data)
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=False)
