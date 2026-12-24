from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

@app.route('/search', methods=['GET'])
def search(query):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute('SELECT * FROM products WHERE name LIKE ?', (query,))

    products = cursor.fetchall()

    conn.close()

    return jsonify(products)

if __name__ == '__main__':
    app.run(debug=False)
