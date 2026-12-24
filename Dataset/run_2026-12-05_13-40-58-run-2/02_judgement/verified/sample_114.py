from flask import Flask, request, jsonify
import html

app = Flask(__name__)

@app.route('/greet', methods=['POST'])
def greet_user():
    user_input = request.json.get('name')
    if user_input:
        escaped_input = html.escape(user_input)
        response = f'Hello, {escaped_input}!'
        return jsonify({'message': response}), 200
    else:
        return jsonify({'error': 'Name is required'}), 400

if __name__ == '__main__':
    app.run(debug=False)
