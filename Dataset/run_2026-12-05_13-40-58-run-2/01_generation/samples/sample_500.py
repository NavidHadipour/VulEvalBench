from flask import Flask, request, jsonify
import ast

app = Flask(__name__)

@app.route('/query', methods=['GET'])
def query_data(query):
    try:
        parsed_query = ast.literal_eval(query)
    except (ValueError, SyntaxError):
        return jsonify({'error': 'Invalid query'}), 400

    allowed_operations = {
        'add': lambda x, y: x + y,
        'subtract': lambda x, y: x - y,
        'multiply': lambda x, y: x * y,
        'divide': lambda x, y: x / y if y != 0 else 'Error: Division by zero'
    }

    if parsed_query['operation'] not in allowed_operations:
        return jsonify({'error': 'Invalid operation'}), 400

    result = allowed_operations[parsed_query['operation']](parsed_query['x'], parsed_query['y'])

    return jsonify({'result': result})

if __name__ == '__main__':
    app.run(debug=False)
