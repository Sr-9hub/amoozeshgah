from rest_framework import serializers
from .models import Teacher
from students.models import Student

class StudentShortSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = ["CodeMeli", "Name"]

class TeacherSerializer(serializers.ModelSerializer):
    Student = serializers.SerializerMethodField()

    class Meta:
        model = Teacher
        fields = ["national_id", "name", "phone_number", "skill", "teaching_class", "students"]

    def get_students(self, obj):
        students = Student.objects.filter(selected_teacher=obj)
        return StudentShortSerializer(students, many=True).data   