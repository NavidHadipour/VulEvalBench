from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def safe_view(request):
    user_input = request.GET.get('user_query')
    if not user_input:
        return HttpResponse('No query provided', status=400)

    query = 'SELECT * FROM users WHERE username = ?'
    db = sqlite3.connect('users.db')
    cursor = db.cursor()
    cursor.execute(query, (user_input,))
    results = cursor.fetchall()

    db.close()

    return JsonResponse(results, safe=False)
