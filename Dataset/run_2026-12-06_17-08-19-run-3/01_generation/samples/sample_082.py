from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/greet', methods=['GET'])
def greet():
    name = request.args.get('name', 'Guest')
    return f'<html><body>Hello, {name}!</body></html>'

if __name__ == '__main__':
    app.run()
