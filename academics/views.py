from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from .models import Course, Subject  # ✅ Course, Subject
from .serializers import (
    CourseSerializer, SubjectSerializer,
    CourseCreateSerializer, SubjectCreateSerializer  # ✅ Course*
)
from rest_framework.response import Response
from rest_framework import status

# Courses
class CourseListCreateView(APIView):  # ✅ Course*
    permission_classes = [IsAuthenticated]

    def get(self, request):
        courses = Course.objects.prefetch_related('subject_set')  # ✅ Course
        serializer = CourseSerializer(courses, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = CourseCreateSerializer(data=request.data)  # ✅ Course*
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# Subjects
class SubjectListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        subjects = Subject.objects.select_related('course')  # ✅ course
        serializer = SubjectSerializer(subjects, many=True)
        return Response(serializer.data)
    
    def post(self, request):
        serializer = SubjectCreateSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
