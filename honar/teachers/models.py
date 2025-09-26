from django.db import models
from users.models import CustomUser
# Create your models here.
CLASS_CHOICES = [
    ("painting", "نقاشی"),
    ("watercolor", "آب رنگ"),
    ("khatati", "خطاطی"),
]


class Teacher(models.Model):
    User = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name="teacher_profile")
    CodeMeli = models.CharField(max_length=10, primary_key=True)
    Name = models.CharField(max_length=50)
    PhoneNumber = models.CharField(max_length=12, unique=True)
    skill = models.CharField(max_length=50, choices=CLASS_CHOICES)
    teaching_class = models.CharField(max_length=50, choices=CLASS_CHOICES)

    
    def __str__(self):
        return f"{self.Name} / {self.TeachingClass}"
