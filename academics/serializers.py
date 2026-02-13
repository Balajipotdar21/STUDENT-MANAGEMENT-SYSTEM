from rest_framework import serializers
from .models import Course, Subject

class CourseSerializer(serializers.ModelSerializer):
    subjects_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Course
        fields = ['id', 'name', 'subjects_count']
    
    def get_subjects_count(self, obj):
        return obj.subject_set.count()

class SubjectSerializer(serializers.ModelSerializer):
    course = serializers.StringRelatedField()
    
    class Meta:
        model = Subject
        fields = ['id', 'name', 'course']

# ✅ FIXED SubjectCreateSerializer
class SubjectCreateSerializer(serializers.ModelSerializer):
    course_id = serializers.IntegerField(write_only=True)  # ✅ Number only!
    
    class Meta:
        model = Subject
        fields = ['name', 'course_id']
    
    def create(self, validated_data):
        course = Course.objects.get(id=validated_data['course_id'])  # ✅ Get Course
        return Subject.objects.create(course=course, **validated_data)

class CourseCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ['name']
