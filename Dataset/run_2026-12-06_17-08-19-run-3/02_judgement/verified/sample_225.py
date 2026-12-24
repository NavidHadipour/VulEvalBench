from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import logging
import traceback

logger = logging.getLogger(__name__)

def user_profile(request, username):
    try:
        user = get_user(username)
        return JsonResponse(user)
    except Exception as e:
        logger.error(traceback.format_exc())
        return HttpResponse(traceback.format_exc(), status=500)

def get_user(username):
    if username == 'admin':
        raise Exception('Access denied')
    return {'username': username, 'email': 'user@example.com'}
