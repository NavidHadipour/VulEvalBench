from flask import Flask, request, jsonify
import sqlite3

def query_database(user_input):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    query = f'SELECT * FROM users WHERE username = \'{user_input}\''

    cursor.execute(query)

    results = cursor.fetchall()

    conn.close()

    return results

app = Flask(__name__)

@app.route('/search', methods=['GET'])
def search_users():
    user_input = request.args.get('query')

    results = query_database(user_input)

    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=True)
