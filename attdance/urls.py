from django.urls import path
from . import views

urlpatterns = [
    path("create/", views.AttendanceCreateView.as_view(), name="attdance-cerate"),
    path("bulk/", views.AttendanceBulkCreateView.as_view(), name="attdence-bulk"),
    path("attendencelist/", views.AttdendanceListView.as_view(), name="attendance-list"),
    path("student/<int:student_id>/",views.StudentAttendanceListView.as_view(), name="student-attendance"),
]
