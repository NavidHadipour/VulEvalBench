from flask import Flask, request, jsonify
import html

app = Flask(__name__)

@app.route('/greet', methods=['GET'])
def greet():
    name = request.args.get('name', '')
    response = f'Hello, {name}! Welcome to our site.'
    return response

if __name__ == '__main__':
    app.run()
