from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def vulnerable_view(request):
    user_input = request.GET.get('user_query')
    connection = sqlite3.connect('example.db')
    cursor = connection.cursor()
    query = f'SELECT * FROM users WHERE username = \'{user_input}\''
    cursor.execute(query)
    results = cursor.fetchall()
    connection.close()
    return JsonResponse(results, safe=False)
