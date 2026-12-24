from django.http import JsonResponse
from django.shortcuts import render
import json

def my_view(request):
    data = request.GET.get('data')
    if data is not None:
        try:
            parsed_data = json.loads(data)
            return JsonResponse(parsed_data)
        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON'}, status=400)
    return render(request, 'my_template.html')
