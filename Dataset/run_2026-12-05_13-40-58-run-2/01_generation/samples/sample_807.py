from flask import Flask, request, jsonify
import ast

app = Flask(__name__)

@app.route('/execute', methods=['POST'])
def execute_code():
    data = request.json
    try:
        parsed_data = ast.literal_eval(data['input'])
        if not isinstance(parsed_data, dict):
            return jsonify({'error': 'Input must be a dictionary'}), 400

        safe_operations = {
            'print': lambda x: print(x),
            'sum': lambda x: sum(x),
            'len': lambda x: len(x),
        }

        operation_name = parsed_data.get('operation', 'print')
        if operation_name in safe_operations:
            result = safe_operations[operation_name](parsed_data.get('value'))
            return jsonify({'result': result}), 200
        else:
            return jsonify({'error': 'Invalid operation'}), 400

    except (ValueError, SyntaxError) as e:
        return jsonify({'error': 'Invalid input'}), 400

if __name__ == '__main__':
    app.run(debug=False)
