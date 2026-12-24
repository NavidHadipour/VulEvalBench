from flask import Flask, request, jsonify
import html

app = Flask(__name__)

@app.route('/process', methods=['POST'])
def process_data():
    user_input = request.form.get('user_input')
    if user_input:
        escaped_input = html.escape(user_input)
        response = f'<div>Your input: {escaped_input}</div>'
        return jsonify({'message': response})
    else:
        return jsonify({'error': 'No input provided'})

if __name__ == '__main__':
    app.run(debug=False)
