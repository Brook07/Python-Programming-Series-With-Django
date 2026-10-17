from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Include all teacher API endpoints under /teacherapi/
    path('teacherapi/', include('api.urls')),
    path('api-auth/', include('rest_framework.urls')), 
]
