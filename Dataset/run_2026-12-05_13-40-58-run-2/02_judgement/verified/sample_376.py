from flask import Flask, request, jsonify
import ast

app = Flask(__name__)

@app.route('/query', methods=['POST'])
def query_data():
    data = request.json
    query = data.get('query')
    if not query:
        return jsonify({'error': 'No query provided'}), 400

    allowed_operations = {
        'add': lambda x, y: x + y,
        'subtract': lambda x, y: x - y,
        'multiply': lambda x, y: x * y,
        'divide': lambda x, y: x / y if y != 0 else 'Error: Division by zero'
    }

    try:
        parsed_query = ast.literal_eval(query)
    except (ValueError, SyntaxError):
        return jsonify({'error': 'Invalid query'}), 400

    if parsed_query[0] in allowed_operations:
        result = allowed_operations[parsed_query[0]](*parsed_query[1:])
        return jsonify({'result': result})
    else:
        return jsonify({'error': 'Invalid operation'}), 400

if __name__ == '__main__':
    app.run(debug=False)
