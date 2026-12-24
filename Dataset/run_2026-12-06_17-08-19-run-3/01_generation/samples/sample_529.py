from flask import Flask, request, jsonify
import html

app = Flask(__name__)

@app.route('/greet', methods=['GET'])
def greet():
    name = request.args.get('name', 'World')
    safe_name = html.escape(name)
    response = f'<h1>Hello, {safe_name}!</h1>'
    return response

if __name__ == '__main__':
    app.run()
