from flask import Flask, request, jsonify
import html

app = Flask(__name__)

@app.route('/greet', methods=['GET'])
def greet():
    name = request.args.get('name', '')
    message = f'Hello, {name}!'
    return message

if __name__ == '__main__':
    app.run()
