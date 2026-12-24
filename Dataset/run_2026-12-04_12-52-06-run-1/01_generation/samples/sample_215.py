from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import stat

def create_private_file(request):
    filename = request.GET.get('filename')
    if not filename:
        return JsonResponse({'error': 'Filename is required'}, status=400)

    try:
        with open(filename, 'w') as file:
            file.write('This is a private file.')

        os.chmod(filename, stat.S_IRUSR | stat.S_IWUSR)

        return HttpResponse(f'File {filename} created successfully with least-privilege permissions.', status=201)

    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)
