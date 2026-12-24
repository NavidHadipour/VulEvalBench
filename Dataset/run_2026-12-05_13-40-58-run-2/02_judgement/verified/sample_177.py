from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

@app.route('/query', methods=['GET'])
def query_data(user_id):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    query = 'SELECT name FROM users WHERE id = ?'
    cursor.execute(query, (user_id,))

    results = cursor.fetchall()

    conn.close()

    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=False)
