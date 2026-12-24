from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3
from urllib.parse import parse_qs

def my_view(request):
    query_params = parse_qs(request.GET)
    user_data = query_params.get('user_data', [None])[0]
    if user_data:
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE username = ?', (user_data,))
        result = cursor.fetchone()
        conn.close()
        if result:
            return HttpResponse('User found', status=200)
        else:
            return HttpResponse('User not found', status=404)
    else:
        return HttpResponse('No user data provided', status=400)

if __name__ == '__main__':
    my_view(None)
