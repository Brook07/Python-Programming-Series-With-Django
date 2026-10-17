from django.urls import path
from . import views

# Explicit URL patterns for each CRUD operation
# This is more granular than using a Router — each action gets its own URL
urlpatterns = [
    # READ endpoints -> throttle_scope = 'view_teacher' (5/hour)
    path('teachers/', views.TeacherList.as_view()),                  # List all teachers
    path('teachers/<int:pk>/', views.TeacherRetrieve.as_view()),     # Get one teacher by ID

    # WRITE endpoints -> throttle_scope = 'modify_teacher' (2/day)
    path('teachers/create/', views.TeacherCreate.as_view()),         # Create new teacher
    path('teachers/<int:pk>/update/', views.TeacherUpdate.as_view()),# Update teacher
    path('teachers/<int:pk>/delete/', views.TeacherDestroy.as_view()),# Delete teacher
]
