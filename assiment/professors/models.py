from django.db import models

class Course(models.Model):
    code = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=120)
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.code} — {self.name}"


class Professor(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField(unique=True)
    # Course is in the SAME app → reference 'Course' (not 'professors.Course')
    assigned_courses = models.ManyToManyField(
        'Course', blank=True, related_name='professors'
    )

    def __str__(self):
        return self.name
