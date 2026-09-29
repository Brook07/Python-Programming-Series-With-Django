from django.http import JsonResponse

from .models import Student
from serilizers import StudentSerializer

# Create your views here
def student_list(request):
    students = Student.objects.all()
    serializer = StudentSerializer(students, many=True)
    return JsonResponse(serializer.data, safe=False)
