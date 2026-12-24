from flask import Flask, request, jsonify
import ast

app = Flask(__name__)

@app.route('/eval', methods=['POST'])
def eval_expression():
    user_input = request.get_json().get('expression', '')
    try:
        parsed = ast.parse(user_input, mode='eval')
        result = eval(compile(parsed, filename='<ast>', mode='eval'))
        return jsonify({'result': result}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run()
