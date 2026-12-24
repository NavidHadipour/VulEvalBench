from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def my_view(request):
    user_input = request.GET.get('q')
    connection = sqlite3.connect('mydatabase.db')
    cursor = connection.cursor()
    query = "SELECT * FROM users WHERE username LIKE '%" + user_input + "%'"
    cursor.execute(query)
    results = cursor.fetchall()
    connection.close()
    return JsonResponse(results)
