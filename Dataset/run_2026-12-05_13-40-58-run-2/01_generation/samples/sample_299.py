from flask import Flask, request, jsonify
import ast

app = Flask(__name__)

@app.route('/execute', methods=['POST'])
def execute_code():
    code_input = request.json.get('code')
    try:
        code = ast.literal_eval(code_input)
        result = code()
        return jsonify({'result': result})
    except Exception as e:
        return jsonify({'error': str(e)})

if __name__ == '__main__':
    app.run(debug=True)
