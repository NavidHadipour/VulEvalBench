from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import json

def safe_view(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        if 'user_id' in data:
            user_id = data['user_id']
            return JsonResponse({'message': f'User ID {user_id} retrieved successfully.'})
        else:
            return JsonResponse({'error': 'Invalid request data'}, status=400)
    else:
        return HttpResponse('Method not allowed', status=405)
