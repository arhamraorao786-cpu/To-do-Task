from django.urls import path
from .views import taskviewset
from rest_framework.routers import DefaultRouter
router = DefaultRouter()
router.register('tasks',taskviewset,basename="task")
urlpatterns = router.urls
