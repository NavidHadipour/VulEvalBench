from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

@app.route('/query', methods=['GET'])
def query_data(query_str):
    try:
        conn = sqlite3.connect('example.db')
        cursor = conn.cursor()

        user_input = request.args.get('user_input', '')

        sql_query = f'SELECT * FROM users WHERE username = \'{user_input}\''

        cursor.execute(sql_query)
        results = cursor.fetchall()

        conn.close()

        return jsonify(results)

    except sqlite3.Error as e:
        return jsonify({'error': 'Database error'}), 500

    except Exception as e:
        return jsonify({'error': 'An error occurred'}), 400

if __name__ == '__main__':
    app.run(debug=True)
