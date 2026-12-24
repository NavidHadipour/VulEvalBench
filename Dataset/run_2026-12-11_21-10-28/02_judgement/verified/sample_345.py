from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

from datetime import datetime

def index(request):
    username = request.GET.get('username', '')
    password = request.GET.get('password', '')
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    query = f'SELECT * FROM users WHERE username = \"{username}" AND password = \"{password}" AND last_login = \"{timestamp}"'

    connection = sqlite3.connect('example.db')
    cursor = connection.cursor()
    cursor.execute(query)
    result = cursor.fetchall()

    connection.close()

    if result:
        return JsonResponse({'message': 'Login successful'})
    else:
        return JsonResponse({'message': 'Login failed'}),
