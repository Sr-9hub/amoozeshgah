from rest_framework import serializers
from .models import Student

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = ["national_id", "name", "age", "phone_number", "selected_class", "selected_teacher"]