from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def getScreens(request):
    screens = [
        '/screens/home',
        '/screens/detail',
        '/screens/projectCreate',
        '/screens/taskCreate',
        '/screens/userList',
        '/screens/userCreate',
    ]
    return Response(screens)