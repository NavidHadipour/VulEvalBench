from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import sqlite3

def my_view(request):
    if request.method == 'POST':
        user_input = request.POST.get('user_input')
        
        connection = sqlite3.connect('my_database.db')
        cursor = connection.cursor()
        query = 'SELECT * FROM my_table WHERE column_name = ?'
        cursor.execute(query, (user_input,))
        results = cursor.fetchall()
        connection.close()
        
        return JsonResponse(results)
    else:
        return render(request, 'my_template.html')
