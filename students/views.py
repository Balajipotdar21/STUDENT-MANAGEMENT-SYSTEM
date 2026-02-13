from django.shortcuts import render
from .models import Student
from .serializers import StudentSerializer
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from .permissions import IsAdminOnly
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Q
from django.db.models import Sum

from attdance.models import Attedance
from attdance.serializers import AttendanceSerializer
from results.models import Result
from results.serializers import ResultSerializer
# Create your views here.
        

class StudentListCreateView(APIView):
    permission_classes=[IsAdminOnly,]

    def get(self, request):
        students=Student.objects.all()
        serializer=StudentSerializer(students, many=True)
        return Response(serializer.data)
    
    def post(self, request):
        serializer=StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

class StudentDetailView(APIView):
    permission_classes=[IsAuthenticated,]

    def get_object(self, pk):
        try:
            return Student.objects.get(pk=pk)
        except Student.DoesNotExist:
            return None
    
    def get(self, request, pk):
        student=self.get_object(pk)
        if not student:
            return Response({"error":"Student not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer=StudentSerializer(student)
        return Response(serializer.data)
    
    def put(self, request, pk):
        student=self.get_object(pk)
        if not student:
            return Response({"error":"Student not Found"},status=status.HTTP_404_NOT_FOUND)
        serializer=StudentSerializer(student, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def patch(self, request, pk):
        student=self.get_object(pk)

        if not student:
            return Response({"error": "Student not Found"}, status=status.HTTP_404_NOT_FOUND)
        serializer=StudentSerializer(student, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, pk):
        student=self.get_object(pk)
        if not student:
            return Response({"error":"Student not found"}, status=status.HTTP_404_NOT_FOUND)
        student.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
class StudentSearchView(APIView):
    permission_classes=[IsAuthenticated]

    def get(self, request):
        query=request.query_params.get("q", "").strip().rstrip('/')
        students=Student.objects.all()

        if query:
            students=students.filter(
                Q(name__icontains=query) |
                Q(email__icontains=query) |
                Q(roll_no__icontains=query) |
                Q(status__icontains=query)
            )
        else:
            return Response({"message": "Search query required (?q=...)", "results": []}, status=status.HTTP_400_BAD_REQUEST)

        serializer=StudentSerializer(students,many=True)
        return Response({
            "query": query,
            "count": students.count(),  # 0 दाखवा जर नाही सापडले
            "results": serializer.data
        })
        #return Response(serializer.data, status=status.HTTP_200_OK,)


class StudentAttendanceView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, student_id):
        attendances = Attedance.objects.filter(student_id=student_id)
        
        # Status wise count
        present_count = attendances.filter(status='PRESENT').count()
        absent_count = attendances.filter(status='ABSENT').count()
        late_count = attendances.filter(status='LATE').count()
        total_count = attendances.count()
        
        attendance_list = attendances.order_by('-date')
        serializer = AttendanceSerializer(attendance_list, many=True)
        
        return Response({
            "student_id": student_id,
            "attendance_summary": {
                "total": total_count,
                "present": present_count,    # 40
                "absent": absent_count,      # 5
                "late": late_count,          # 7
                "present_percentage": round((present_count/total_count*100), 2) if total_count > 0 else 0
            },
            "attendances": serializer.data
        })
    
#3. Result View (students/views.py):
class StudentResultsView(APIView):
    permission_classes=[IsAuthenticated]

    def get(self, request, student_id):
        results=Result.objects.filter(student_id=student_id)
# Summary calculation
        total_marks=results.aggregate(total=Sum('marks'))['total'] or 0
        avg_marks=round(total_marks / results.count(), 2) if results.count() > 0 else 0
        subjects_count=results.values('subject').distinct().count()

        serializer=ResultSerializer(results.order_by('-id'), many=True)

        return Response({
            "student_id": student_id,
            "result_summery":{
                "total_subject":subjects_count,
                "total_marks": total_marks,
                "average_marks":avg_marks,
                "grade_distribuation":{
                    "A+":results.filter(grade='A+').count(),
                    "A":results.filter(grade='A').count(),
                    "B+":results.filter(grade='B+').count(),
                    "B":results.filter(grade='B').count(),
                    "C":results.filter(grade='C').count(),
                    "F":results.filter(grade='F').count(),
                }
            },
            "results": serializer.data
        })