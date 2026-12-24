from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def my_view(request):
    user_input = request.GET.get('user_input')
    if user_input:
        conn = sqlite3.connect('example.db')
        cursor = conn.cursor()
        query = f'SELECT * FROM users WHERE username = \'{user_input}\''
        cursor.execute(query)
        result = cursor.fetchall()
        conn.close()
        return JsonResponse(result)
    else:
        return HttpResponse('No user input provided')
