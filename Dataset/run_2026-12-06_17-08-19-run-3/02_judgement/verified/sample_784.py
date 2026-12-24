from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/parse', methods=['POST'])
def parse_data():
    data = request.get_json()
    return jsonify(data)

if __name__ == '__main__':
    app.run(port=5000)
