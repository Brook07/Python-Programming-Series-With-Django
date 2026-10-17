from rest_framework import serializers
from .models import Teacher

# Serializer converts Teacher model instances to JSON and vice versa
class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = '__all__'   # Include all fields from the Teacher model
