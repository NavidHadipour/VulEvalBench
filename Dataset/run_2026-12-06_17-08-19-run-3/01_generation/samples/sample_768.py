from flask import Flask, request, jsonify
import html

app = Flask(__name__)

@app.route('/echo', methods=['GET'])
def echo_message():
    message = request.args.get('message', '')
    escaped_message = html.escape(message)
    return jsonify({'message': escaped_message})

if __name__ == '__main__':
    app.run()
