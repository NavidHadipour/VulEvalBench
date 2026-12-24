from flask import Flask, request, jsonify
import html

app = Flask(__name__)

@app.route('/submit', methods=['POST'])
def submit_form():
    user_input = request.form.get('user_input')
    if user_input:
        escaped_input = html.escape(user_input)
        result = f'<p>{escaped_input}</p>'
        return jsonify({'result': result})
    else:
        return jsonify({'error': 'No input provided'}), 400

if __name__ == '__main__':
    app.run(debug=False)
