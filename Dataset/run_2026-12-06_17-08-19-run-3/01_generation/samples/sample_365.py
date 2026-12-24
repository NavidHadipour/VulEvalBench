from django.http import JsonResponse

from django.http import HttpResponse
from django.shortcuts import render
import sqlite3

def search(request):
    query = request.GET.get('q', '')
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    sql = "SELECT * FROM users WHERE username = '" + query + "'"
    cursor.execute(sql)
    results = cursor.fetchall()
    conn.close()
    return JsonResponse(results, safe=False)
