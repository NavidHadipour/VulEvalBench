from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def my_view(request):
    user_input = request.GET.get('user_input')
    if user_input:
        conn = sqlite3.connect('my_database.db')
        cursor = conn.cursor()
        query = 'SELECT * FROM my_table WHERE column_name = ?'
        cursor.execute(query, (user_input,))
        results = cursor.fetchall()
        conn.close()
        return JsonResponse(results, safe=False)
    else:
        return HttpResponse('No input provided', status=400)
