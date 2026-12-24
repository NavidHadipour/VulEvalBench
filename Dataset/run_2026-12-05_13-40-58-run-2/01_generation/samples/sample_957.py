from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

@app.route('/search', methods=['GET'])
def search():
    query = request.args.get('query')
    connection = sqlite3.connect('example.db')
    cursor = connection.cursor()
    cursor.execute('SELECT * FROM products WHERE name LIKE ?', ('%' + query + '%',))
    results = cursor.fetchall()
    connection.close()
    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=False)
