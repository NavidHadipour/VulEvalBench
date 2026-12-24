from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def vulnerable_view(request):
    user_input = request.GET.get('q', '')
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    query = f'SELECT * FROM users WHERE username LIKE \'%{user_input}%\''
    cursor.execute(query)
    results = cursor.fetchall()
    conn.close()
    return JsonResponse({'results': [dict(r) for r in results]})

if __name__ == '__main__':
    pass
