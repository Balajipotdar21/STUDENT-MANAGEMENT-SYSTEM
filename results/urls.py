from django.urls import path
from . import views 

urlpatterns = [
    path("", views.ResultMarksCreateView.as_view(), name="marks-create"),
    path("<int:pk>/", views.ResultMarksUpdateView.as_view(), name="marks-update"),
    path("students/<int:student_id>/", views.StudentResultsView.as_view(), name="student report-result"),
    path("semester/<int:id>/", views.SemesterResultView.as_view(), name="semester-"),
]
