from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

class Student(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField(unique=True)
    enrolled_courses = models.ManyToManyField(
        'professors.Course', blank=True, related_name='students'
    )

    def __str__(self):
        return self.name
   

# Create your models here.
class Users(AbstractUser):
    ROLE=[
        ('student', 'Student'),
        ('professor', 'Professor'),
        ('admin', 'Admin'),
    ]
    role=models.CharField(max_length=10, choices=ROLE)
    def __str__(self):
        return self.username