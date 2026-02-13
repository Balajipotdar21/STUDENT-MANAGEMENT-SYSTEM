from django.contrib import admin
from .models import Course, Subject  # ✅ Course, Subject

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'subjects_count']
    search_fields = ['name']
    
    def subjects_count(self, obj):
        return obj.subject_set.count()
    subjects_count.short_description = 'Subjects Count'

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'course']
    list_filter = ['course']
    search_fields = ['name', 'course__name']
