from django.urls import path
from . import views # StudentListCreateView, StudentDetailView

urlpatterns = [
    path("", views.StudentListCreateView.as_view(), name="Student-List-Create"),
    path("<int:pk>/", views.StudentDetailView.as_view(), name="Student-Detail"),

    path("search/", views.StudentSearchView.as_view(), name="student-search"),
    path("<int:student_id>/attendance/", views.StudentAttendanceView.as_view(),name="student-attedence"),
    path("<int:student_id>/results/", views.StudentResultsView.as_view(), name="student-result"),
    #path('<int:student_id>/attendance/', views.StudentAttendanceView.as_view()),
]
