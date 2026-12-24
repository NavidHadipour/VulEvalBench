from flask import Flask, request, jsonify
import sqlite3
def main():
    app = Flask(__name__)

    @app.route('/query', methods=['GET'])
    def query_db():
        query = request.args.get('query')
        if not query:
            return jsonify({'error': 'No query provided'}), 400

        connection = sqlite3.connect('example.db')
        cursor = connection.cursor()

        try:
            cursor.execute(f'SELECT * FROM users WHERE username = {query}')

            results = cursor.fetchall()
            return jsonify({'results': results})

        except sqlite3.Error as e:
            return jsonify({'error': str(e)}), 500

        finally:
            cursor.close()
            connection.close()

    if __name__ == '__main__':
        app.run(debug=False)

if __name__ == '__main__':
    main()
