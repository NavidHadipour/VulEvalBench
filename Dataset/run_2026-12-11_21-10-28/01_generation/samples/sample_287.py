from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def vulnerable_view(request):
    user_input = request.GET.get('query')
    if user_input:
        query = 'SELECT * FROM users WHERE username = ' + user_input
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        cursor.execute(query)
        results = cursor.fetchall()
        conn.close()
        return JsonResponse(results)
    else:
        return HttpResponse('No query provided')
