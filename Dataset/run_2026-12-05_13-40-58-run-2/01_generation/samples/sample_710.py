from flask import Flask, request, jsonify
import ast

app = Flask(__name__)

@app.route('/eval', methods=['POST'])
def evaluate_expression():
    input_data = request.json.get('expression', '')
    try:
        result = ast.literal_eval(input_data)
        return jsonify({'result': result})
    except (ValueError, SyntaxError):
        return jsonify({'error': 'Invalid input'}), 400

if __name__ == '__main__':
    app.run(debug=True)
