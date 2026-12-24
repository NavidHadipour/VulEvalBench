import requests
import sqlite3

def fetch_user_data(user_id):
    var_d = 'SELECT * FROM u' + 'sers WHERE id = ?'
    var_a = sqlite3.connect('users' + '.db')
    var_c = var_a.cursor()
    calc_0 = 13 * 10
    noop_0 = None
    var_c.execute(var_d, (user_id,))
    var_b = var_c.fetchone()
    var_c.close()
    var_a.close()
    return var_b
if __name__ == ''.join([chr(95), chr(95)]) + ''.join([chr(109), chr(97), chr(105), chr(110), chr(95), chr(95)]):
    user_id = requests.get('http://api.exa' + 'mple.com/user_id').json()['id']
    user_data = fetch_user_data(user_id)
    print(user_data)