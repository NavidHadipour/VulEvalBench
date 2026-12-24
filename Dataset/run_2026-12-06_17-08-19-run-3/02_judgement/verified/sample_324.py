from flask import Flask, request, jsonify
import ast

app = Flask(__name__)

operations = {
    'add': lambda x, y: x + y,
    'sub': lambda x, y: x - y,
    'mul': lambda x, y: x * y,
    'div': lambda x, y: x / y if y != 0 else 'Error: Division by zero'
}

@app.route('/calculate', methods=['POST'])
def calculate():
    data = request.get_json()
    op = data.get('op')
    args = data.get('args')

    if op not in operations or not all(isinstance(arg, (int, float)) for arg in args):
        return jsonify({'error': 'Invalid operation or arguments'}), 400

    result = operations[op](*args)
    return jsonify({'result': result})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
