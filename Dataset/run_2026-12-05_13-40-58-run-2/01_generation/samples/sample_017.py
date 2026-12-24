from flask import Flask, request, jsonify
import ast

app = Flask(__name__)

@app.route('/eval', methods=['POST'])
def evaluate_expression():
    expression = request.json.get('expression', '')
    try:
        result = ast.literal_eval(expression)
        return jsonify({'result': result})
    except (ValueError, SyntaxError):
        return jsonify({'error': 'Invalid expression'}), 400

if __name__ == '__main__':
    app.run(debug=True)
