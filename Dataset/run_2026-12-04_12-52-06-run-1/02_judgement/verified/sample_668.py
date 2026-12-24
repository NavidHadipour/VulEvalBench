from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
import ssl

def my_view(request):
    url = 'https://example.com/api/data'
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        return JsonResponse(data)
    except requests.exceptions.RequestException as e:
        return HttpResponse(str(e), status=500)

if __name__ == '__main__':
    pass
