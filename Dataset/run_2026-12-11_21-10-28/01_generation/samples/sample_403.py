from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3
def vulnerable_view(request):
    user_input = request.GET.get('id')
    connection = sqlite3.connect('database.db')
    cursor = connection.cursor()
    query = f'SELECT * FROM users WHERE id = {user_input}'
    cursor.execute(query)
    results = cursor.fetchall()
    connection.close()
    return JsonResponse(results, safe=False)
