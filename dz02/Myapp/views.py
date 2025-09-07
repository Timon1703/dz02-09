from django.shortcuts import render
from django.http import JsonResponse,HttpResponse
from django.core.serializers.json import DjangoJSONEncoder
import json

def request_info(request):
    context = {
        'method': request.method,
        'path': request.path,
        'remote_addr': request.META.get('REMOTA_ADDR', 'Не определён'),
        'user_agent': request.META.get('HTTP_USER_AGENT', 'Не определён'),
        'get_params': dict(request.GET)
    }
    return render(request, 'request_info.html', context)

def user_profile(reques,username,post_id):
    if post_id <= 0:
        raise Http404("ID поста должен быть положительным числом")
    return HttpResponse(
    """    
    Args:
        request: объект HttpRequest
        username (str): имя пользователя
        post_id (int): идентификатор поста
    
    Returns:
        HttpResponse: ответ с информацией о пользователе и посте
    """
    "Профиль пользователя {username}. Вы просматриваете пост № {post_id}.")


def greet(request ,name=None ,message="Добро пожаловать"):
    return HttpResponse(
        """
        Args:
            request: объект HttpRequest
            name (str, optinal): имя пользователя
            message (str, optinal): сообщение (по умолчанию "Добро пожаловать")
        Returns:
            HttpResponse: приветственное сообщение
        """
        "Привет, {name}! {message}."
    )

    








# Create your views here.
