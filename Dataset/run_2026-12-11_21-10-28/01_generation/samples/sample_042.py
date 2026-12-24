from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

@app.route('/query', methods=['GET'])
def query_db():
    user_input = request.args.get('query')
    if user_input:
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        query = f'SELECT * FROM users WHERE username = {user_input}'
        cursor.execute(query)
        results = cursor.fetchall()
        conn.close()
        return jsonify(results)
    else:
        return jsonify({'error': 'No query provided'}), 400

if __name__ == '__main__':
    app.run(debug=False)
