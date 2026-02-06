from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def getRoutes(request):
    routes = [
        '/api/v1/projects',
        '/api/v1/projects/<id>',
        '/api/v1/projects/create',
        '/api/v1/projects/<id>/task/create',
        '/api/v1/users',
        '/api/v1/users/create',
    ]
    return Response(routes)