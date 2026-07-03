from .models import Task
from rest_framework import serializers
class Members(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields='__all__'
        