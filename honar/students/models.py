from django.db import models
from users.models import CustomUser
from teachers.models import Teacher, CLASS_CHOICES
# Create your models here.

class Student(models.Model):
    User = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='student_profile')
    CodeMeli = models.CharField(max_length=10, primary_key=True)
    Name = models.CharField(max_length=50)
    Age = models.PositiveIntegerField()
    PhoneNumber = models.CharField(max_length=12, unique=True)
    SelectedClass = models.CharField(max_length=10, choices=CLASS_CHOICES, null=True, blank=True)
    SelectedTeacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.Name} ({self.SelectedClass})"