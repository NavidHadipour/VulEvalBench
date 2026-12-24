from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

@app.route('/search', methods=['GET'])
def search(query):
    sql = 'SELECT * FROM users WHERE name LIKE ?'
    user_input = request.args.get('q', '').strip()
    connection = sqlite3.connect('users.db')
    cursor = connection.cursor()
    cursor.execute(sql, ('%' + user_input + '%',))
    results = cursor.fetchall()
    connection.close()
    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=False)
