from django.contrib import admin
from .models import Result
# Register your models here.

@admin.register(Result)
class ResultAdmin(admin.ModelAdmin):
    list_display=("id", "student", "subject", "marks","grade")
    list_filter=("subject",)
    search_fields=("staudent__name",)