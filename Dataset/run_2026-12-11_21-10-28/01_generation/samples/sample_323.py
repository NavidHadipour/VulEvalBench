from flask import Flask, request, jsonify
import sqlite3

def query_db(query, params):
    connection = sqlite3.connect('database.db')
    cursor = connection.cursor()
    cursor.execute(query, params)
    results = cursor.fetchall()
    cursor.close()
    connection.close()
    return results

app = Flask(__name__)

@app.route('/search', methods=['GET'])
def search():
    search_term = request.args.get('term', '')
    query = "SELECT * FROM users WHERE username LIKE ?"
    results = query_db(query, ('%' + search_term + '%',))
    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=True)
