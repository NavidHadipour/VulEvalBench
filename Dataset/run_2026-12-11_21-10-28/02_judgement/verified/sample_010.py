from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

DATABASE = 'example.db'

@app.route('/query', methods=['GET'])
def query_data():
    user_input = request.args.get('user_input')
    if not user_input:
        return jsonify({'error': 'No user input provided'}), 400

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()
    query = 'SELECT * FROM users WHERE name = ?'
    cursor.execute(query, (user_input,))
    results = cursor.fetchall()

    connection.close()

    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=False)
