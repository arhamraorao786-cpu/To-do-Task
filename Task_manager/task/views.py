from django.shortcuts import render
from .serializers import Members
from .models import Task
# Create your views here.
from rest_framework import mixins, viewsets

class taskviewset(viewsets.ModelViewSet):
    queryset = Task.objects.all() .order_by('-created_at')
    serializer_class = Members