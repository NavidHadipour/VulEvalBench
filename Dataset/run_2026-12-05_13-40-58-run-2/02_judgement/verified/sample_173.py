from flask import Flask, request, jsonify
import ast

app = Flask(__name__)

@app.route('/execute', methods=['POST'])
def execute_code():
    code = request.json.get('code')
    if code:
        try:
            exec(compile(code, '<string>', 'exec'))
            return jsonify({'result': 'Code executed successfully'}), 200
        except Exception as e:
            return jsonify({'error': 'Error executing code: ' + str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
