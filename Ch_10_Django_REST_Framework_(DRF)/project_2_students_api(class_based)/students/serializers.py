from rest_framework import serializers

from .models import Student


class StudentSerializer(serializers.ModelSerializer):
    # ModelSerializer builds fields and create/update behavior from Student.
    class Meta:
        model = Student
        fields = ['id', 'name', 'email', 'age']