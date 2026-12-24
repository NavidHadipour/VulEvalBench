from flask import Flask, request, jsonify
import html

app = Flask(__name__)

@app.route('/greet', methods=['GET'])
def greet():
    name = request.args.get('name', 'Guest')
    escaped_name = html.escape(name)
    response = f'<html><body><h1>Hello, {escaped_name}!</h1></body></html>'
    return response

if __name__ == '__main__':
    app.run()
