from django.db import models


class Course(models.Model):
    """Represents a course listing in the learning portal."""

    title = models.CharField(max_length=200)
    category = models.CharField(max_length=100)
    instructor = models.CharField(max_length=100)
    partner = models.CharField(max_length=100)
    level = models.CharField(max_length=50)
    duration_weeks = models.IntegerField()
    rating = models.CharField(max_length=10)
    students_enrolled = models.IntegerField()
    image_name = models.CharField(max_length=100)
    description = models.CharField(max_length=500)
    syllabus = models.CharField(max_length=500)
    created_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.title
