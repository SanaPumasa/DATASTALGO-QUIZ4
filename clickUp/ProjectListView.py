from django.views.generic import ListView
from .models import Project
from .serializers import ProjectSerializer
from .permissions import IsAdminorManager

class ProjectListView(ListView):
    model = Project
    template_name = 'clickUp/project_list.html'
    context_object_name = 'projects'
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = [IsAdminorManager]