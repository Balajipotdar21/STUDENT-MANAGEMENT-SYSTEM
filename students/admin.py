from django.contrib import admin
from .models import Student
# Register your models here.

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display=("id", "name", "roll_no", "email", "status", "created_at")
    list_filter=("status",)
    search_fields=("name", "email", "roll_no")
    ordering=("-created_at",)