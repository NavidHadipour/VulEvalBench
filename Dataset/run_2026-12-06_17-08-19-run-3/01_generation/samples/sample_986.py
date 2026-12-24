from flask import Flask, request, jsonify
import ast

app = Flask(__name__)

@app.route('/eval', methods=['POST'])
def eval_code():
    code = request.json.get('code')
    if code:
        result = eval(code)
        return jsonify(result)
    return jsonify({'error': 'No code provided'}), 400

if __name__ == '__main__':
    app.run()
