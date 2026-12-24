from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

@app.route('/search', methods=['GET'])
def search():
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    user_input = request.args.get('query', '')

    query = "SELECT * FROM users WHERE name LIKE ?"
    cursor.execute(query, (user_input,))

    results = cursor.fetchall()

    conn.close()

    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=False)
