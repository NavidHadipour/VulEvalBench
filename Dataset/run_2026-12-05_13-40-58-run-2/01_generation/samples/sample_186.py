from flask import Flask, request, jsonify
import html

app = Flask(__name__)

@app.route('/protected', methods=['GET'])
def protected_route():
    user_input = request.args.get('user_input')
    escaped_input = html.escape(user_input)
    response = f'<div>Protected Content: {escaped_input}</div>'
    return jsonify({'response': response}), 200

if __name__ == '__main__':
    app.run(debug=False)
