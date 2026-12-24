from flask import Flask, request, jsonify
import html

app = Flask(__name__)

@app.route('/greet', methods=['GET'])
def greet():
    name = request.args.get('name')
    if not name:
        return jsonify({'error': 'Name is required'}), 400
    response = f'<html><body><h1>Hello, {name}!</h1></body></html>'
    return response

if __name__ == '__main__':
    app.run()
