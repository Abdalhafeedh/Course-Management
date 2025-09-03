from django.db import models

class Assignment(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    date = models.DateField()

    course = models.ForeignKey(
        'professors.Course', on_delete=models.CASCADE, related_name='assignments'
    )
    created_by = models.ForeignKey(
        'professors.Professor', on_delete=models.SET_NULL,
        null=True, blank=True, related_name='created_assignments'
    )

    def __str__(self):
        return f"{self.title}"
