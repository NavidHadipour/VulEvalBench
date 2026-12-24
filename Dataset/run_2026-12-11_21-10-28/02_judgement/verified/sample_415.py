from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

DATABASE = 'mydatabase.db'

def my_view(request):
    user_input = request.GET.get('user_input')
    if user_input:
        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()
        query = 'SELECT * FROM users WHERE username = ' + user_input
        cursor.execute(query)
        results = cursor.fetchall()
        conn.close()
        return JsonResponse(results, safe=False)
    else:
        return HttpResponse('No input provided', status=400)
