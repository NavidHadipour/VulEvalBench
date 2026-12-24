from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import html

def my_view(request):
    user_input = request.GET.get('input')
    return HttpResponse(f'<h1>Welcome, {user_input}!</h1>')

def index(request):
    return render(request, 'index.html')

from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('my-view/', views.my_view, name='my_view'),
]
