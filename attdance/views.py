from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from .models import  Attedance
from .serializers import AttendanceSerializer
from students.models import Student
from students.permissions import IsAdminOnly


class AttdendanceListView(APIView):
    permission_classes=[IsAuthenticated]

    def get(self, request):
        attendances=Attedance.objects.all().order_by('-date')
        serializer=AttendanceSerializer(attendances, many=True)
        return Response(serializer.data)
    
    
class AttendanceCreateView(APIView):  # ← तुमचा code
    permission_classes = [IsAdminOnly]

    def post(self, request):
        serializer = AttendanceSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
# attendance/views.py - Complete AttendanceBulkCreateView
class AttendanceBulkCreateView(APIView):
    permission_classes = [IsAdminOnly]

    def post(self, request):
        print("Full request.data:", request.data)  # Debug print
        
        records = request.data.get('records', [])
        date_str = request.data.get('date')
        
        print("date_str:", date_str)
        print("records:", records)
        
        if not date_str or not records:
            return Response({"error": "date and records required"}, status=400)

        created = []
        errors = []

        for idx, item in enumerate(records):
            data = {
                "student": item.get("student"),
                "date": date_str,  # ← येथे date null होत असेल
                "status": item.get("status", "").upper(),
            }
            print(f"Record {idx} data:", data)  # Debug
            
            serializer = AttendanceSerializer(data=data)
            if serializer.is_valid():
                serializer.save()
                created.append(serializer.data)
            else:
                errors.append({"record": idx, "errors": serializer.errors})

        response_data = {"created": created}
        if errors:
            response_data["errors"] = errors
            return Response(response_data, status=400)
        
        return Response(response_data, status=201)


class StudentAttendanceListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, student_id):
        attendances = Attedance.objects.filter(student_id=student_id).order_by('-date')
        serializer = AttendanceSerializer(attendances, many=True)
        return Response(serializer.data)
