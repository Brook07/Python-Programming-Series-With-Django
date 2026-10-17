from .models import Teacher
from .serializers import TeacherSerializer
from rest_framework.generics import (
    ListAPIView,
    CreateAPIView,
    RetrieveAPIView,
    UpdateAPIView,
    DestroyAPIView,
)

# ScopedRateThrottle allows DIFFERENT rate limits for DIFFERENT views/endpoints.
# Each view must declare a throttle_scope that maps to a key in DEFAULT_THROTTLE_RATES.
# The throttle key is formed as: <scope>_<user_id_or_IP>
from rest_framework.throttling import ScopedRateThrottle


# -----------------------------------------------------------------------
# READ-ONLY views — use scope 'view_teacher'
# Rate limit defined in settings.py under 'view_teacher': '5/hour'
# This means anyone (or any user) can only LIST or RETRIEVE 5 times/hour
# -----------------------------------------------------------------------

class TeacherList(ListAPIView):
    """
    GET /teacherapi/teachers/
    Lists all teachers. Throttle scope: 'view_teacher' (5 requests/hour)
    """
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer
    throttle_classes = [ScopedRateThrottle]   # Use scoped throttle
    throttle_scope = 'view_teacher'           # Maps to settings DEFAULT_THROTTLE_RATES['view_teacher']


class TeacherRetrieve(RetrieveAPIView):
    """
    GET /teacherapi/teachers/<pk>/
    Retrieves a single teacher. Throttle scope: 'view_teacher' (5 requests/hour)
    """
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = 'view_teacher'


# -----------------------------------------------------------------------
# WRITE views — use scope 'modify_teacher'
# Rate limit defined in settings.py under 'modify_teacher': '2/day'
# This means create/update/delete can only happen 2 times per day
# Keeps the data safe from accidental or malicious bulk modifications
# -----------------------------------------------------------------------

class TeacherCreate(CreateAPIView):
    """
    POST /teacherapi/teachers/create/
    Creates a new teacher. Throttle scope: 'modify_teacher' (2 requests/day)
    """
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = 'modify_teacher'         # Maps to settings DEFAULT_THROTTLE_RATES['modify_teacher']


class TeacherUpdate(UpdateAPIView):
    """
    PUT/PATCH /teacherapi/teachers/<pk>/update/
    Updates a teacher record. Throttle scope: 'modify_teacher' (2 requests/day)
    """
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = 'modify_teacher'


class TeacherDestroy(DestroyAPIView):
    """
    DELETE /teacherapi/teachers/<pk>/delete/
    Deletes a teacher record. Throttle scope: 'modify_teacher' (2 requests/day)
    """
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = 'modify_teacher'
