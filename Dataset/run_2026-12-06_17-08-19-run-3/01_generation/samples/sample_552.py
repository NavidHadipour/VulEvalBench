from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import tempfile

def create_temp_file(request):
    try:
        with tempfile.NamedTemporaryFile(delete=False) as temp_file:
            temp_path = temp_file.name
            with open(temp_path, 'w') as f:
                f.write('Example content')
            return JsonResponse({'message': 'File created successfully', 'path': temp_path})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)
