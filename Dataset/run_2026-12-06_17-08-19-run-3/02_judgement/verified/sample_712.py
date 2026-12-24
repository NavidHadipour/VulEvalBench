from flask import Flask, request, jsonify
import html

app = Flask(__name__)

@app.route('/greet', methods=['GET'])
def greet_user():
    name = request.args.get('name', 'Guest')
    safe_name = html.escape(name)
    response = {
        'greeting': f'Hello, {safe_name}!'
    }
    return jsonify(response)

if __name__ == '__main__':
    app.run()
