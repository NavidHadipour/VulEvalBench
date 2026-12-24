from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os

def my_view(request):
    user_input = request.GET.get('file_path', '')
    base_dir = os.path.abspath('base_directory')

    full_path = os.path.join(base_dir, user_input)

    try:
        with open(full_path, 'r') as file:
            content = file.read()
            return JsonResponse({'content': content})
    except FileNotFoundError:
        return HttpResponse('File not found', status=404)
    except Exception as e:
        return HttpResponse(f'An error occurred: {e}', status=500)

if __name__ == '__main__':
    pass
