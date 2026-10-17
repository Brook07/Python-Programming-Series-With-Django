from rest_framework.routers import DefaultRouter
from . import views

# Router automatically generates URL patterns for all CRUD actions
# (list, create, retrieve, update, partial_update, destroy)
router = DefaultRouter()
router.register('teachers', views.TeacherModelViewSet, basename='teacher')

urlpatterns = router.urls
