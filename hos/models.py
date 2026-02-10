

# Create your models here.
from django.db import models

class Doctor(models.Model):
    Name = models.CharField(max_length=100)
    Spacialzation = models.CharField(max_length=100)
    Mobile = models.IntegerField()
    Day = models.CharField(max_length=20)
    Time = models.CharField(max_length=40)

class Appoint(models.Model):
    Name = models.CharField(max_length=100)
    Mobile = models.IntegerField()
    Male = models.BooleanField(default=True)
    
    Address = models.CharField(max_length=20)
    Age = models.IntegerField()
    Department = models.CharField(max_length=100)
    Date = models.DateField()
    

class Ambulance(models.Model):
    Name = models.CharField(max_length=100)
    Mobile = models.IntegerField()
    Address = models.CharField(max_length=100,default=True)
    Ambulance = models.CharField(max_length=20)   