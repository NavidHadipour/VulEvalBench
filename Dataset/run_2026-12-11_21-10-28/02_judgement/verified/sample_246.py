from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def query_user_info(user_id):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    query = 'SELECT name, email FROM users WHERE id = ?'
    cursor.execute(query, (user_id,))
    user_info = cursor.fetchone()
    conn.close()
    return JsonResponse(user_info)

def view_user_info(request, user_id):
    user_info = query_user_info(user_id)
    return HttpResponse(user_info, content_type='application/json')

def index(request):
    return render(request, 'index.html')
