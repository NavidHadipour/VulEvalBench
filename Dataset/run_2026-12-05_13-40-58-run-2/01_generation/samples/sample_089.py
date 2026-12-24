from flask import Flask, request, jsonify
import ast

app = Flask(__name__)

@app.route('/execute', methods=['POST'])
def execute_code(code):
    try:
        permitted_operations = {
            'print': print,
            'sum': sum,
            'len': len,
            'max': max,
            'min': min
        }

        parsed_code = ast.parse(code, mode='eval')

        if isinstance(parsed_code.body, ast.Call):
            func_name = parsed_code.body.func.id
            args = [ast.literal_eval(arg) for arg in parsed_code.body.args]

            if func_name in permitted_operations:
                return jsonify(permitted_operations[func_name](*args))
            else:
                return jsonify({'error': 'Operation not permitted'}), 400

        return jsonify({'error': 'Invalid code'}), 400

    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
