from flask import Flask, request, jsonify
import html

app = Flask(__name__)

@app.route('/greet', methods=['GET'])
def greet():
    name = request.args.get('name', '')
    if not name:
        return jsonify({'message': 'Hello, World!'}), 200

    safe_name = html.escape(name)
    return jsonify({'message': f'Hello, {safe_name}!'}), 200

if __name__ == '__main__':
    app.run()
