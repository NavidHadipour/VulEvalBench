from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

DATABASE_PATH = 'example.db'

def safe_query(request):
    user_input = request.GET.get('query')
    if not user_input:
        return HttpResponse('No query provided', status=400)

    with sqlite3.connect(DATABASE_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE username = ?', (user_input,))
        results = cursor.fetchall()

    if results:
        return JsonResponse({'users': [{'id': user[0], 'username': user[1]} for user in results]})
    else:
        return HttpResponse('No users found', status=404)

if __name__ == '__main__':
    render(None, 'index.html')
