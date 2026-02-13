from django.urls import path
from . import views

urlpatterns = [
    path('courses/', views.CourseListCreateView.as_view(), name='courses-list-create'),
    path('subjects/', views.SubjectListCreateView.as_view(), name='subjects-list-create'),
]
