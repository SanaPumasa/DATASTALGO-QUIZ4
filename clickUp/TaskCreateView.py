from django.views.generic import CreateView
from .models import Project
from .permissions import IsAdminorManager

class TaskCreateView(CreateView):
    model = Project
    template_name = 'clickUp/task_create.html'
    context_object_name = 'projects'
    queryset = Project.objects.all()
    permission_classes = [IsAdminorManager]