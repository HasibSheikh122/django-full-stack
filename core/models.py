from django.db import models

# Create your models here.

class Student(models.Model):
    name = models.CharField(max_length=100, blank=True, null=True)
    roll = models.IntegerField(blank=True, null=True, unique=True)
    department = models.CharField(max_length=500, blank=True, null=True)

    def __str__(self):
        return self.name
