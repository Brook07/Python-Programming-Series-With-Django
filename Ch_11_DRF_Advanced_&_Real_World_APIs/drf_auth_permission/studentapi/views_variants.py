# Earlier stages of views.py shown in the tutorial, kept for reference only
# (not used by urls.py).
from .models import Student
from .serializers import StudentSerializer
from rest_framework import viewsets
from rest_framework.authentication import BasicAuthentication
from rest_framework.permissions import IsAuthenticated, AllowAny

class StudentModelViewSet1(viewsets.ModelViewSet):
  queryset = Student.objects.all()
  serializer_class = StudentSerializer


class StudentModelViewSet2(viewsets.ModelViewSet):
  queryset = Student.objects.all()
  serializer_class = StudentSerializer
  authentication_classes=[BasicAuthentication]
  permission_classes=[AllowAny]


class StudentModelViewSet3(viewsets.ModelViewSet):
  queryset = Student.objects.all()
  serializer_class = StudentSerializer
