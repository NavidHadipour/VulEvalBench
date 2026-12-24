from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def safe_query(request):
    user_input = request.GET.get('query')
    if user_input is None:
        return HttpResponse('Query parameter missing', status=400)

    with sqlite3.connect('example.db') as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE username = ?', (user_input,))
        results = cursor.fetchall()

    return JsonResponse(results, safe=False)

def main(request):
    return render(request, 'index.html')

if __name__ == '__main__':
    pass
