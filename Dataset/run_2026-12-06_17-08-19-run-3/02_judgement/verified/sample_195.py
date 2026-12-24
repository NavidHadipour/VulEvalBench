from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

from django.conf import settings

DATABASE_PATH = settings.DATABASE_PATH

def search_user(request):
    query = request.GET.get('query')
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    sql = f"SELECT * FROM users WHERE name LIKE '%{query}%'"
    cursor.execute(sql)
    results = cursor.fetchall()
    cursor.close()
    conn.close()
    return JsonResponse({'users': results})
