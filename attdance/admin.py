from django.contrib import admin
from .models import Attedance
# Register your models here.


@admin.register(Attedance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display=("id", "student", "date","status")
    list_filter=("date", "status")
    search_fields=("student__name",)