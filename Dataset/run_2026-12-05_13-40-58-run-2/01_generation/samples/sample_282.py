from flask import Flask, request, jsonify
import ast
import os

app = Flask(__name__)

@app.route('/execute', methods=['POST'])
def execute_code():
    try:
        data = request.json
        if not isinstance(data, dict) or 'code' not in data or 'args' not in data:
            return jsonify({'error': 'Invalid input'}), 400

        allowed_operations = {
            'print': lambda x: print(x),
            'sum': lambda x: sum(x),
            'max': lambda x: max(x),
            'min': lambda x: min(x)
        }

        operation = data['code']
        args = data['args']

        if operation in allowed_operations:
            result = allowed_operations[operation](*args)
            return jsonify({'result': result}), 200
        else:
            return jsonify({'error': 'Operation not allowed'}), 403

    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
