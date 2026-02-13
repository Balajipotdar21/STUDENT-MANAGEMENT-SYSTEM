from rest_framework import serializers
from .models import Attedance
from students.models import Student

class AttendanceSerializer(serializers.ModelSerializer):
    student_name = serializers.CharField(source='student.name', read_only=True)
    student_roll_no = serializers.CharField(source='student.roll_no', read_only=True)
    
    class Meta:
        model = Attedance
        fields = [
            'id', 
            'student', 
            'student_name', 
            'student_roll_no',
            'date', 
            'status', 
        ]
        read_only_fields = ['student_name', 'student_roll_no']
    
    def validate_student(self, value):
        """Student exist करतो का check करा"""
        if not Student.objects.filter(id=value.id).exists():
            raise serializers.ValidationError("Student not found")
        return value
    
    def validate_date(self, value):
        """Future date नको"""
        from datetime import date
        if value > date.today():
            raise serializers.ValidationError("Future date not allowed")
        return value
