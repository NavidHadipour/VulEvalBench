import sys

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def safe_view(request):
    user_input = request.GET.get('user_input')
    if user_input:
        query = 'SELECT * FROM users WHERE username = ?'
        with sqlite3.connect('mydatabase.db') as conn:
            cursor = conn.cursor()
            cursor.execute(query, (user_input,))
            results = cursor.fetchall()
            return JsonResponse(results, safe=False)
    else:
        return HttpResponse('No user input provided', status=400)

def index(request):
    return render(request, 'index.html')

if __name__ == '__main__':
    from django.core.management import execute_from_command_line
    execute_from_command_line(sys.argv)
