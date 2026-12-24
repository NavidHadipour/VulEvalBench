from flask import Flask, request, jsonify
import html

app = Flask(__name__)

@app.route('/xss', methods=['GET'])
def xss_example():
    user_input = request.args.get('input')
    sanitized_input = html.escape(user_input)
    return jsonify({'message': f'You entered: {sanitized_input}'})

if __name__ == '__main__':
    app.run(debug=True)
