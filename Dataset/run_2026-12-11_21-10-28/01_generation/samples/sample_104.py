from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

@app.route('/query', methods=['GET'])
def query_database():
    user_input = request.args.get('query')
    if user_input:
        try:
            conn = sqlite3.connect('database.db')
            cursor = conn.cursor()
            query = f'SELECT * FROM users WHERE name = {user_input}'
            cursor.execute(query)
            results = cursor.fetchall()
            conn.close()
            return jsonify(results)
        except sqlite3.Error as e:
            return jsonify({'error': str(e)}), 500
    else:
        return jsonify({'error': 'No query provided'}), 400

if __name__ == '__main__':
    app.run(debug=False)
