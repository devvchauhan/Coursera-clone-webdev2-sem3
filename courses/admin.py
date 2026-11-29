from django.contrib import admin
from .models import Course


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    """Admin configuration for Course records."""

    list_display = ('title', 'category', 'instructor', 'level', 'duration_weeks', 'created_date')
    search_fields = ('title', 'category', 'instructor')
    list_filter = ('category', 'level')
