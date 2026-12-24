from flask import Flask, request, jsonify
import ast

app = Flask(__name__)

OPERATIONS = {
    'add': lambda x, y: x + y,
    'subtract': lambda x, y: x - y,
    'multiply': lambda x, y: x * y,
    'divide': lambda x, y: x / y if y != 0 else 'Error: Division by zero'
}

@app.route('/calculate', methods=['POST'])
def calculate():
    data = request.get_json()
    operation = data.get('operation')
    args = data.get('args', [])

    if operation not in OPERATIONS:
        return jsonify({'error': 'Invalid operation'}), 400

    try:
        result = OPERATIONS[operation](*args)
        return jsonify({'result': result}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run()
