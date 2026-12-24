from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import os
import tempfile

secure_temp_file = tempfile.NamedTemporaryFile(delete=False)
secure_temp_file.write(b'Secure data')
secure_temp_file.close()

return JsonResponse({'file_path': secure_temp_file.name})
