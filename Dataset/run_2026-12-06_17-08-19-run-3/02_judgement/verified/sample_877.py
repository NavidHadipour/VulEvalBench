from flask import Flask, request, jsonify
import ast

app = Flask(__name__)

OPERATIONS = {
    'add': lambda x, y: x + y,
    'subtract': lambda x, y: x - y,
    'multiply': lambda x, y: x * y,
    'divide': lambda x, y: x / y if y != 0 else None
}

@app.route('/calculate', methods=['POST'])
def calculate():
    data = request.json
    operation = data.get('operation')
    args = data.get('args', [])
    if operation in OPERATIONS and all(isinstance(arg, (int, float)) for arg in args):
        result = OPERATIONS[operation](*args)
        return jsonify({'result': result})
    else:
        return jsonify({'error': 'Invalid operation or arguments'}), 400

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000)
