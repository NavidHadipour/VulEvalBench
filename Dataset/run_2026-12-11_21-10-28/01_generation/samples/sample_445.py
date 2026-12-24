from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def search(request):
    query = request.GET.get('query', '')
    con = sqlite3.connect('database.db')
    cur = con.cursor()
    cur.execute('SELECT * FROM users WHERE username LIKE ?', ('%' + query + '%',))
    users = cur.fetchall()
    con.close()
    return JsonResponse({'users': users})
