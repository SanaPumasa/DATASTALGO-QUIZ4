from rest_framework import serializers
from .models import Project, Task, CustomUserModel
from datetime import date


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUserModel
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'role', 'password']
        extra_kwargs = {
            'password': {'write_only': True}
        }
    
    def create(self, validated_data):
        user = CustomUserModel.objects.create_user(**validated_data)
        return user


class UserListSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUserModel
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'role']


class TaskSerializer(serializers.ModelSerializer):
    user_assigned_detail = UserListSerializer(source='user_assigned', read_only=True)
    project_name = serializers.CharField(source='project.project_name', read_only=True)
    
    class Meta:
        model = Task
        fields = [
            'id', 'project', 'project_name', 'task_name', 'task_description', 
            'status', 'hours_consumed', 'user_assigned', 
            'user_assigned_detail', 'start_date', 'end_date',
            'completed_at', 'created_at', 'updated_at'
        ]
        read_only_fields = ['hours_consumed', 'completed_at']
    
    def validate(self, data):
        if data.get('start_date') and data.get('end_date'):
            if data['start_date'] > data['end_date']:
                raise serializers.ValidationError({
                    "end_date": "End date must be after start date"
                })
        return data
    
    def create(self, validated_data):
        today = date.today()
        start_date = validated_data.get('start_date')
        
        if start_date == today:
            validated_data['status'] = 'IN PROGRESS'
        else:
            validated_data['status'] = 'CREATED'
        
        return super().create(validated_data)


class ProjectSerializer(serializers.ModelSerializer):
    tasks = TaskSerializer(many=True, read_only=True)
    task_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Project
        fields = [
            'id', 'project_name', 'project_description', 
            'status', 'hours_consumed', 'start_date', 'end_date',
            'tasks', 'task_count', 'created_at', 'updated_at'
        ]
        read_only_fields = ['hours_consumed']
    
    def get_task_count(self, obj):
        return obj.tasks.count()
    
    def validate(self, data):
        if data.get('start_date') and data.get('end_date'):
            if data['start_date'] > data['end_date']:
                raise serializers.ValidationError({
                    "end_date": "End date must be after start date"
                })
        return data
    
    def create(self, validated_data):
        today = date.today()
        start_date = validated_data.get('start_date')
        
        if start_date == today:
            validated_data['status'] = 'IN PROGRESS'
        else:
            validated_data['status'] = 'CREATED'
        
        return super().create(validated_data)


class ProjectListSerializer(serializers.ModelSerializer):
    task_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Project
        fields = [
            'id', 'project_name', 'project_description', 
            'status', 'hours_consumed', 'start_date', 'end_date',
            'task_count', 'created_at', 'updated_at'
        ]
    
    def get_task_count(self, obj):
        return obj.tasks.count()