from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def query_database(request):
    query = request.GET.get('query')
    if query:
        conn = sqlite3.connect('example.db')
        cursor = conn.cursor()
        result = cursor.execute(query).fetchall()
        conn.close()
        return JsonResponse(result)
    else:
        return HttpResponse('No query provided')
