from django.db import models
from django.contrib.auth.models import AbstractUser

class Project(models.Model):
    project_name = models.CharField(max_length=255)
    project_description = models.TextField()
    status = models.CharField(max_length=50)
    hours_consumed = models.FloatField()
    start_date = models.DateField()
    end_date = models.DateField()
    _id = models.AutoField(primary_key=True, editable=False)
    
    def __str__(self):
        return self.project_name

class Task(models.Model):
    project = models.ForeignKey(Project, related_name='tasks', on_delete=models.CASCADE)
    task_name = models.CharField(max_length=255)
    task_description = models.TextField()
    status = models.CharField(max_length=50)
    hours_consumed = models.FloatField()
    user_assigned = models.CharField(max_length=255)
    start_date = models.DateField()
    end_date = models.DateField()
    _id = models.AutoField(primary_key=True, editable=False)
    
    def __str__(self):
        return self.task_name

class CustomUserModel(AbstractUser):
    ROLE_CHOICES = [
        ('ADMIN', 'Admin'),
        ('MANAGER', 'Manager'),
        ('USER', 'User'),
    ]
    
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='USER')
    
    groups = models.ManyToManyField(
        'auth.Group',
        related_name='custom_user_set',
        blank=True,
        verbose_name='groups',
        help_text='The groups this user belongs to.'
    )
    
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='custom_user_set',
        blank=True,
        verbose_name='user permissions',
        help_text='Specific permissions for this user.'
    )
    
    class Meta:
        db_table = 'users'
        
    def __str__(self):
        return f"{self.username} - {self.role}" 
# Create your models here.
