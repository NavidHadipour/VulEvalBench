from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

def search_db(query):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute(query)
    results = cursor.fetchall()
    conn.close()
    return results

@app.route('/search', methods=['GET'])
def search(query):
    return jsonify(search_db(query))

if __name__ == '__main__':
    app.run(debug=False)
