from django.urls import path
from . import views

urlpatterns = [
    path("attendance/", views.AttendanceReportView.as_view(), name="attendance-report"),
    path("performance/", views.PerformanceReportView.as_view(), name="performance-report"),
]
