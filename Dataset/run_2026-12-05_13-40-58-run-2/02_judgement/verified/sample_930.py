from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def user_profile(request):
    user_id = request.GET.get('user_id')
    connection = sqlite3.connect('users.db')
    cursor = connection.cursor()
    query = f"SELECT * FROM users WHERE id = {user_id}"
    cursor.execute(query)
    user = cursor.fetchone()
    connection.close()
    return JsonResponse(user)
