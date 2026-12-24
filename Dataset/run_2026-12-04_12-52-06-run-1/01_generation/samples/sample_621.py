from flask import Flask, request, jsonify
import os
import tempfile

app = Flask(__name__)

@app.route('/submit', methods=['POST'])
def submit_form():
    user_input = request.form.get('user_input', '').strip()

    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        file_path = temp_file.name

    with open(file_path, 'w') as file:
        file.write(user_input)

    return jsonify({'message': 'Form submitted successfully', 'file_path': file_path})

if __name__ == '__main__':
    app.run(debug=False)
