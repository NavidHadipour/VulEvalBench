from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def my_view(request):
    user_input = request.GET.get('user_input', '')
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE username = ?', (user_input,))
    results = cursor.fetchall()
    conn.close()
    return JsonResponse(results, safe=False)

if __name__ == '__main__':
    my_view(None)
