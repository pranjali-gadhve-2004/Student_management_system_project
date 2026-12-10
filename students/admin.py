from django.contrib import admin
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("student_id", "name", "age", "course", "marks")
    search_fields = ("student_id", "name", "course")
    list_filter = ("course",)
