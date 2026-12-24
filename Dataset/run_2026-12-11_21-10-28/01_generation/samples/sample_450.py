from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

@app.route('/search', methods=['GET'])
def search(query):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    escaped_query = sqlite3.escape_string(query)

    cursor.execute('SELECT * FROM items WHERE name LIKE ?', ('%' + escaped_query + '%',))

    results = cursor.fetchall()

    conn.close()

    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=False)
