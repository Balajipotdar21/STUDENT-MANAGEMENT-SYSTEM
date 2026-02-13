from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from attdance.models import Attedance
from django.db import models
# Create your views here.

class AttendanceReportView(APIView):
    permission_classes=[IsAuthenticated]
    def get(self, request):
        report=(
            Attedance.objects.values("student_name")
            .annotate(total=models.Count("id"))
        )
        return Response(report)
    
class PerformanceReportView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        report = (
            Attedance.objects
            .values("student__name")
            .annotate(avg_marks=models.Avg("marks"))
        )
        return Response(report)
