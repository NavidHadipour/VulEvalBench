from flask import Flask, request, jsonify
import ast

app = Flask(__name__)

@app.route('/execute', methods=['POST'])
def execute_code():
    data = request.json
    code = data.get('code', '')
    
    allowed_operations = {'print', 'len', 'range', 'list', 'dict', 'set', 'int', 'float'}
    operations = set(ast.parse(code, mode='eval').body.body[0].children)
    if not operations.issubset(allowed_operations):
        return jsonify({'error': 'Invalid or unsafe code'}), 400
    
    try:
        result = eval(code)
        return jsonify({'result': result})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
