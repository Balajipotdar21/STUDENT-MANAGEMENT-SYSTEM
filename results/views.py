from rest_framework.views import APIView
from .models import Result
from academics.models import Subject, Course
from .serializers import ResultSerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from students.permissions import IsAdminOnly
from django.shortcuts import get_object_or_404
from django.db.models import Sum, Count


# Create your views here.

class ResultMarksCreateView(APIView):
    permission_classes=[IsAdminOnly]

    def post(self, request):
        serializer=ResultSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
class ResultMarksUpdateView(APIView):
    permission_classes=[IsAdminOnly]

    def put(self, request, pk):
        result=get_object_or_404(Result, pk=pk)
        serializer=ResultSerializer(result, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        

class StudentResultsView(APIView):
    permission_classes=[IsAuthenticated]
    
    def get(self, request, student_id):
        results=Result.objects.filter(student_id=student_id)

        if not results.exists():
            return Response({"error":"No results found"}, status=status.HTTP_404_NOT_FOUND)
        #summery calculation
        summary_data=results.aggregate(
            total_marks=Sum('marks'),
            count=Count('id')
        )
        total_marks=summary_data['total_marks'] or 0
        avg_marks=round(total_marks / summary_data['count'], 2) if summary_data['count'] > 0 else 0

        grade_dist=results.values('grade').annotate(count=Count('grade'))
        grade_dict={item['grade']: item['count'] for item in grade_dist}
        serializer=ResultSerializer(results.order_by('-marks'), many=True)
        return Response({
            "student_id":student_id,
            "summery":{
                "total_marks":total_marks,
                "average_marks":avg_marks,
                "total_subjects":summary_data['count'],
                "grade_distribution":grade_dict
            },
            "results":serializer.data
        })


class SemesterResultView(APIView):
    permission_classes=[IsAuthenticated]

    def get(self, request, id):
        subject=Subject.objects.filter(subject__course_id=id)
        serializer=ResultSerializer(subject and Course, many=True)
        return Response(serializer.data)