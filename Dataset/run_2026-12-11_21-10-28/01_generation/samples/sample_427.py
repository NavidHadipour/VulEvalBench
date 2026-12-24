from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def example_view(request):
    user_input = request.GET.get('search', '')
    query = 'SELECT * FROM users WHERE username LIKE ?'
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    cursor.execute(query, ('%' + user_input + '%',))
    results = cursor.fetchall()
    conn.close()
    return JsonResponse(results, safe=False)

if __name__ == '__main__':
    render('', {})
