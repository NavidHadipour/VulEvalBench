from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

@app.route('/search', methods=['GET'])
def search():
    query = request.args.get('q', '')
    conn = sqlite3.connect('data.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM items WHERE name LIKE ?', ('%' + query + '%',))
    items = cursor.fetchall()
    conn.close()
    return jsonify(items)

if __name__ == '__main__':
    app.run(debug=False)
