from django.db import models

# Create your models here.
class student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField(default=0)
    date_of_birth = models.DateField()
    location = models.CharField(max_length=100)
    
    def __str__(self):
        return self.name
    
class teacher(models.Model):
    student_reference = models.ForeignKey(student,null =True,on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    age = models.IntegerField(default=0)
    subject = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    
    def __str__(self):
        return self.name
    
class ranksheet(models.Model):
    tamil = models.IntegerField()
    english = models.IntegerField()   
    maths = models.IntegerField()
    science = models.IntegerField()
    social = models.IntegerField()
    total = models.IntegerField()
    avarage = models.FloatField()
    result = models.BooleanField()
    

    