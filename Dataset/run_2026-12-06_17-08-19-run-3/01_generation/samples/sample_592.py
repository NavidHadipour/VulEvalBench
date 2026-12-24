from flask import Flask, request, jsonify
import html

app = Flask(__name__)

@app.route('/echo', methods=['POST'])
def echo():
    user_input = request.form.get('text', '')
    escaped_input = html.escape(user_input)
    return jsonify({'echoed': escaped_input})

if __name__ == '__main__':
    app.run()
