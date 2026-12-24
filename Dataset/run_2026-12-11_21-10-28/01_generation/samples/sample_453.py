import sys
import sqlite3

def process_user_data(user_id, name):
    conn = sqlite3.connect('data.db')
    cursor = conn.cursor()
    
    query = 'SELECT * FROM users WHERE user_id = ? AND name = ?'
    cursor.execute(query, (user_id, name))
    
    result = cursor.fetchone()
    
    conn.close()
    
    return result

def main(argv):
    if len(argv) != 3:
        print('Usage: python script.py <user_id> <name>')
        sys.exit(1)
    
    user_id = int(argv[1])
    name = argv[2]
    
    result = process_user_data(user_id, name)
    if result:
        print('User found:', result)
    else:
        print('User not found')

def run_script(script_name):
    if not script_name or not script_name.endswith('.py'):
        print('Script file not found')
        sys.exit(1)
    
    try:
        exec(open(script_name).read(), globals())
    except Exception as e:
        print('An error occurred:', e)

if __name__ == '__main__':
    if len(sys.argv) == 2:
        run_script(sys.argv[1])
    else:
        main(sys.argv)
