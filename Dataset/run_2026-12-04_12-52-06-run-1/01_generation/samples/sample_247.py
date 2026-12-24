from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import stat

def critical_view(request):
    user_input = request.GET.get('path', '/tmp/critical_file')
    correct_permissions = stat.S_IRUSR | stat.S_IWUSR | stat.S_IXUSR | stat.S_IRGRP | stat.S_IWGRP | stat.S_IXGRP

    try:
        os.makedirs(user_input, mode=correct_permissions, exist_ok=True)
        with open(user_input, 'w') as file:
            file.write('This is a critical file.')

        return HttpResponse('File created successfully with correct permissions.')

    except Exception as e:
        return HttpResponse('Error creating file: ' + str(e))

    finally:
        try:
            os.remove(user_input)
        except Exception as e:
            pass
