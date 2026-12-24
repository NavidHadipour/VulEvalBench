from flask import Flask, request, jsonify
import ast

app = Flask(__name__)

@app.route('/execute', methods=['POST'])
def execute_code():
    code = request.json.get('code')
    try:
        result = ast.literal_eval(code)
        return jsonify({'result': result})
    except (ValueError, SyntaxError):
        return jsonify({'error': 'Invalid code'}), 400

if __name__ == '__main__':
    app.run(debug=False)
