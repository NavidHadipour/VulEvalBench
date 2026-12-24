from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def vulnerable_view(request):
    user_input = request.GET.get('user_input')
    db_connection = sqlite3.connect('example.db')
    cursor = db_connection.cursor()
    query = 'SELECT * FROM users WHERE username = \'{}\''
    cursor.execute(query.format(user_input))
    results = cursor.fetchall()
    db_connection.close()

    return JsonResponse(results, safe=False)
