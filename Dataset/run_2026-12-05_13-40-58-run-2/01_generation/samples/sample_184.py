from flask import Flask, request, jsonify
import ast

app = Flask(__name__)

@app.route('/execute', methods=['POST'])
def execute():
    data = request.get_json()
    operation = data.get('operation')
    value = data.get('value')

    permitted_operations = {
        'add': lambda a, b: a + b,
        'subtract': lambda a, b: a - b,
        'multiply': lambda a, b: a * b,
        'divide': lambda a, b: a / b if b != 0 else 'Error: Division by zero'
    }

    if operation in permitted_operations:
        result = permitted_operations[operation](value)
    else:
        result = 'Error: Invalid operation'

    return jsonify({'result': result})
