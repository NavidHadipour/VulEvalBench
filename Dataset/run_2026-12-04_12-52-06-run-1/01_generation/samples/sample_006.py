from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import requests
import ssl

def my_view(request):
    try:
        response = requests.get('https://example.com', verify=True)
        response.raise_for_status()
        return JsonResponse(response.json())
    except requests.exceptions.RequestException as e:
        return HttpResponse(f'An error occurred: {e}', status=500)

if __name__ == '__main__':
    pass
