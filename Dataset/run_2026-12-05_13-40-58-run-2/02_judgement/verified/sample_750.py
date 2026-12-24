from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

@app.route('/users', methods=['GET'])
def get_users():
    search_query = request.args.get('search', '')

    sql = f'SELECT * FROM users WHERE name LIKE %s' % search_query

    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute(sql)
    users = cursor.fetchall()
    cursor.close()
    conn.close()

    return jsonify(users)

if __name__ == '__main__':
    app.run(debug=False)
