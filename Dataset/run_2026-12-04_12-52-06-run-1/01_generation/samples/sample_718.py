from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

API_KEY = 'YOUR_SECRET_API_KEY'

def my_view(request):
    user_id = request.GET.get('user_id')
    if user_id is None:
        return JsonResponse({'error': 'User ID is required'}, status=400)

    try:
        response = os.system(f'db_query user_id={user_id} key={API_KEY}')
        result = response.split()
        return JsonResponse({'result': result[1]}, status=200)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)
