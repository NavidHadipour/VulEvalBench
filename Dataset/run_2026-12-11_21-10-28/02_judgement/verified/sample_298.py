from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def index(request):
    user_input = request.GET.get('user_input')
    db_connection = sqlite3.connect('my_database.db')
    cursor = db_connection.cursor()
    query = f'SELECT * FROM users WHERE username = {user_input}'
    cursor.execute(query)
    results = cursor.fetchall()
    db_connection.close()
    return JsonResponse(results, safe=False)
