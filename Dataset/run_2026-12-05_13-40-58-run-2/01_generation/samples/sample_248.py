from flask import Flask, request, jsonify
import html

app = Flask(__name__)

@app.route('/submit', methods=['POST'])
def submit():
    user_input = request.form.get('user_input')
    return jsonify({'response': f'Hello, {user_input}!'}), 200

if __name__ == '__main__':
    app.run(debug=False)
