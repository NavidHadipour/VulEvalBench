from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3


def user_details(request):
    if request.method == 'GET':
        username = request.GET.get('username')

        conn = sqlite3.connect('example.db')
        cursor = conn.cursor()

        cursor.execute('SELECT * FROM User WHERE username = ?', (username,))

        user = cursor.fetchone()

        conn.close()

        if user:
            return JsonResponse({'username': user[0], 'details': user[1:]})
        else:
            return JsonResponse({'error': 'User not found'}, status=404)
    else:
        return HttpResponse('Method not allowed', status=405)
