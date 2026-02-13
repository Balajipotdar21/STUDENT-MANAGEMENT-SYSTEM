from django.db import models
from students.models import Student
from academics.models import Subject,Course
# Create your models here.
class Result(models.Model):
    GRADE_CHOICES=(
        ('A+','A+'),
        ('A', 'A'),
        ('B+','B+'),
        ('B','B'),
        ('C','C'),
        ('F','F'),
    )

    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='results')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    marks = models.IntegerField()
    grade = models.CharField(max_length=5, choices=GRADE_CHOICES)

    def __str__(self):
        return f"{self.student.name} - {self.subject} - {self.grade}"
        