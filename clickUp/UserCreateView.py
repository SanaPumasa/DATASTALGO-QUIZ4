from django.views.generic import CreateView
from .models import Project
from .permissions import IsAdmin

class ProjectCreateView(CreateView):
    model = Project
    template_name = 'clickUp/project_create.html'
    context_object_name = 'projects'
    queryset = Project.objects.all()
    permission_classes = [IsAdmin]