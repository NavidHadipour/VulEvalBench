from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import subprocess
import shlex

def my_view(request):
    user_input = request.GET.get('param', '')

    if not user_input.strip():
        return JsonResponse({'error': 'Input is empty'}), 400

    command = ['ls', '-l', shlex.quote(user_input)]

    try:
        result = subprocess.run(command, capture_output=True, text=True, check=True)
        return JsonResponse({'output': result.stdout}), 200
    except subprocess.CalledProcessError as e:
        return JsonResponse({'error': f'Command failed: {e.stderr}'}), 500

    except Exception as e:
        return JsonResponse({'error': f'An error occurred: {e}'}), 500

    return HttpResponse('Command executed successfully')
