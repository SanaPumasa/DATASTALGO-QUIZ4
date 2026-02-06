from django.views.generic import DetailView
from .models import Project
from .permissions import IsAdminorManager

class ProjectDetailView(DetailView):
    model = Project
    template_name = 'Screens/DetailScreen.jsx'
    context_object_name = 'project'
    permission_classes = [IsAdminorManager]