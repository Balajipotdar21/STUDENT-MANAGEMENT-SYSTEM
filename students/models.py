from django.db import models

# Create your models here.
class Student(models.Model):
    STATUS_CHOICES=(
        ('ACTIVE', 'Active'),
        ('INACTIVE', 'Inactive'),
        ('DROPPED', 'Dropped'),
    )
    name=models.CharField(max_length=100)
    roll_no=models.IntegerField(unique=True)
    email=models.EmailField(unique=True)
    status=models.CharField(max_length=20, choices=STATUS_CHOICES, default='ACTIVE')
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name}:- {self.status}"
    
