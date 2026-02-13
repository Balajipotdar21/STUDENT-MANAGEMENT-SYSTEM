from django.db import models
from students.models import Student
# Create your models here.
class Attedance(models.Model):
    STATUS_CHOICES=(
        ('PRESENT','Present'),
        ('ABSENT','Absent'),
        ('LATE','Late'),
    )
    student=models.ForeignKey(Student,on_delete=models.CASCADE)
    date=models.DateField()
    status=models.CharField(max_length=10, choices=STATUS_CHOICES,default='PRESENT')
    
    