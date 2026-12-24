from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
import ssl

def my_view(request):
    try:
        context = ssl.create_default_context(ssl.Purpose.CLIENT_AUTH)
        context.check_hostname = False
        context.verify_mode = ssl.CERT_NONE

        response = requests.get('https://example.com', verify=context)

        return JsonResponse(response.json())

    except Exception as e:
        return HttpResponse(f'Error: {str(e)}', status=500)
