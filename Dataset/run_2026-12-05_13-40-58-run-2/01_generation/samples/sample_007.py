from flask import Flask, request, jsonify
import ast

app = Flask(__name__)

def execute_operation(operation):
    try:
        safe_operations = {
            'add': lambda x, y: x + y,
            'sub': lambda x, y: x - y,
            'mul': lambda x, y: x * y,
            'div': lambda x, y: x / y if y != 0 else 'Error: Division by zero'
        }

        parsed_operation = ast.literal_eval(operation)

        result = safe_operations[parsed_operation[0]](*parsed_operation[1:])

        return jsonify({'result': result})

    except (KeyError, TypeError, ValueError) as e:
        return jsonify({'error': str(e)}), 400

@app.route('/execute', methods=['POST'])
def handle_request():
    operation = request.json.get('operation', '')

    return execute_operation(operation)

if __name__ == '__main__':
    app.run(debug=False)
