from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
import ssl

from django.conf import settings

class MyView:
    def get(self, request):
        url = request.GET.get('url', 'https://example.com')
        try:
            response = requests.get(url, verify=False)
            return JsonResponse(response.json())
        except requests.exceptions.RequestException as e:
            return JsonResponse({'error': str(e)}, status=500)

def my_view(request):
    view = MyView()
    return view.get(request)
