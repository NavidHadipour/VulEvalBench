from flask import Flask, request, jsonify
import ast

app = Flask(__name__)

def vulnerable_function(user_input):
    try:
        result = ast.literal_eval(user_input)
        return jsonify({'result': result})
    except (ValueError, SyntaxError):
        return jsonify({'error': 'Invalid input'}), 400

@app.route('/vulnerable', methods=['POST'])
def vulnerable_route():
    user_input = request.json.get('input', '')
    return vulnerable_function(user_input)

if __name__ == '__main__':
    app.run(debug=True)
