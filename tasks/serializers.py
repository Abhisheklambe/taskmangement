from rest_framework import serializers
from .models import Task
from accounts.models import User

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        # fields = '__all__'
        fields = ['id', 'title', 'description', 'assigned_to', 'created_by', 'created_at']
        # read_only_fields = ['created_by']
        
        read_only_fields = ['created_by', 'assigned_to', 'created_at']
    # def validate_assigned_to(self, value):
    #     if not User.objects.filter(id=value.id).exists():
    #         raise serializers.ValidationError("User does not exist")
    #     return value