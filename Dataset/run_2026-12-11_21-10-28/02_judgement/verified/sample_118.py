from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

@app.route('/search', methods=['GET'])
def search():
    user_input = request.args.get('query')
    if user_input is not None:
        connection = sqlite3.connect('database.db')
        cursor = connection.cursor()
        query = "SELECT * FROM users WHERE name LIKE ?"
        cursor.execute(query, (user_input,))
        results = cursor.fetchall()
        connection.close()
        return jsonify(results)
    return jsonify([])

if __name__ == '__main__':
    app.run(debug=False)
