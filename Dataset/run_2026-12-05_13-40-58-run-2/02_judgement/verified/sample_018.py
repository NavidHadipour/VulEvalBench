from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def my_view(request):
    user_input = request.GET.get('user_input')
    if not user_input:
        return HttpResponse('No input provided', status=400)
    try:
        conn = sqlite3.connect('example.db')
        cursor = conn.cursor()
        query = 'SELECT * FROM users WHERE username = ' + user_input + ''
        cursor.execute(query)
        results = cursor.fetchall()
        if results:
            return JsonResponse(results)
        else:
            return HttpResponse('No user found', status=404)
    except sqlite3.Error as e:
        return HttpResponse('Database error: ' + str(e), status=500)
    finally:
        conn.close()
