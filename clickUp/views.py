from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import api_view
from django.db.models import Q
from .models import Project, Task, CustomUserModel
from .serializers import (ProjectSerializer, ProjectListSerializer, TaskSerializer, UserSerializer, UserListSerializer)
from .permissions import IsAdmin, IsAdminOrManager


class ProjectListView(generics.ListAPIView):
    serializer_class = ProjectListSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        
        if user.role == 'ADMIN':
            return Project.objects.all()
        else:
            return Project.objects.filter(
                tasks__user_assigned=user
            ).distinct()


class ProjectDetailView(generics.RetrieveAPIView):
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        
        if user.role == 'ADMIN':
            return Project.objects.all()
        else:
            return Project.objects.filter(
                tasks__user_assigned=user
            ).distinct()


class ProjectCreateView(generics.CreateAPIView):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = [IsAdmin]


class ProjectUpdateView(generics.UpdateAPIView):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = [IsAdmin]


class TaskListView(generics.ListAPIView):
    serializer_class = TaskSerializer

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

# Create your views here.
