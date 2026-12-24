from flask import Flask, request, jsonify
import html

app = Flask(__name__)

@app.route('/secure', methods=['POST'])
def secure_endpoint():
    user_input = request.json.get('input')
    if user_input:
        sanitized_input = html.escape(user_input)


        return jsonify({'sanitized': sanitized_input})

if __name__ == '__main__':
    app.run(debug=False)
