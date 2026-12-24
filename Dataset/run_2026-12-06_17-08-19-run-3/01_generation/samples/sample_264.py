from flask import Flask, request, jsonify
import ast

app = Flask(__name__)

@app.route('/eval', methods=['POST'])
def eval_code():
    code = request.json.get('code')
    safe_code = ast.literal_eval(code)
    result = eval(safe_code)
    return jsonify(result)

if __name__ == '__main__':
    app.run()
