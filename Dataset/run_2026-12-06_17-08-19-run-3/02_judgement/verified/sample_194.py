from flask import Flask, request, jsonify
import json

app = Flask(__name__)

@app.route('/parse', methods=['POST'])
def parse_data():
    data = request.json
    return jsonify(data)

if __name__ == '__main__':
    app.run()
