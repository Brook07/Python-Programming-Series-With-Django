from rest_framework import viewsets
from .models import Teacher
from .serializers import TeacherSerializer
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework.authentication import SessionAuthentication

# Import built-in throttle classes from DRF
# AnonRateThrottle  -> limits requests from unauthenticated (anonymous) users by IP
# UserRateThrottle  -> limits requests from authenticated users by user ID
from rest_framework.throttling import AnonRateThrottle, UserRateThrottle


class TeacherModelViewSet(viewsets.ModelViewSet):
    """
    A ViewSet for CRUD operations on Teacher model.

    Throttling applied:
      - Anonymous users  : limited by AnonRateThrottle (rate set in settings.py as 'anon')
      - Authenticated users : limited by UserRateThrottle (rate set in settings.py as 'edu_user')
    """
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer

    # Only logged-in users can modify data; others can only read
    authentication_classes = [SessionAuthentication]
    permission_classes = [IsAuthenticatedOrReadOnly]

    # Apply both throttle classes to this viewset
    # DRF will pick the appropriate one based on whether the user is authenticated
    throttle_classes = [AnonRateThrottle, UserRateThrottle]
