from django.db import models

# Create your models here.

class Course(models.Model):
    name=models.CharField(max_length=50) # semseter 1    B.Tech, M.Tech

    def __str__(self):
        return f"{self.name}"

class Subject(models.Model):
    course=models.ForeignKey(Course, on_delete=models.CASCADE)
    name=models.CharField(max_length=100)    #Maths, Physics

    def __str__(self):
        return f"{self.course.name} - {self.name}"

