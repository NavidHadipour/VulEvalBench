from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import tempfile

from myapp.models import MyModel

def create_temp_file(request):
    try:
        temp_file, temp_path = tempfile.NamedTemporaryFile(delete=False, dir='/tmp')
        try:
            temp_file.write(b'Some data')
            temp_file.close()
            with open(temp_path, 'rb') as f:
                data = f.read()
            MyModel.objects.create(file=temp_path)
            return JsonResponse({'status': 'success', 'data': data.decode()})
        finally:
            os.unlink(temp_path)
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)})
