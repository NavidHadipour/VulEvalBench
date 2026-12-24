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
    args = data.get('args')

    if operation not in OPERATIONS or not isinstance(args, list) or len(args) != 2:
        return jsonify({'error': 'Invalid request'}), 400

    func = OPERATIONS[operation]
    result = func(*args)

    if result is None:
        return jsonify({'error': 'Division by zero'}), 400

    return jsonify({'result': result}), 200

if __name__ == '__main__':
    app.run(debug=False)
