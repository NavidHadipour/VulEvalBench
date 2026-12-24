import sys
import sqlite3
def main():
    if len(sys.argv) < 2:
        print('Usage: python script.py <query>')
        sys.exit(1)

    query = sys.argv[1]

    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    try:
        cursor.execute(query)
        results = cursor.fetchall()
        for row in results:
            print(row)
    except sqlite3.Error as e:
        print(f'Error: {e}')
    finally:
        conn.close()

if __name__ == '__main__':
    main()
