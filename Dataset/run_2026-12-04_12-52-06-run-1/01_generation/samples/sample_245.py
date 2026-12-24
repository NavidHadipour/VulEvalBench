from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import tempfile

def secure_view(request):
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(b'Some data to write to the file')

    return JsonResponse({'status': 'success', 'file_path': temp_file.name})

def dummy_view(request):
    return render(request, 'dummy.html')

html_content = '''
<!DOCTYPE html>
<html>
<head>
    <title>Dummy View</title>
</head>
<body>
    <h1>This is a dummy view</h1>
</body>
</html>
'''

with open('dummy.html', 'w') as file:
    file.write(html_content)

from django.urls import path
from .views import dummy_view

urlpatterns = [
    path('', dummy_view, name='dummy_view'),
]

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('your_project_name.urls')),
]
