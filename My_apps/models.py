from django.db import models
import datetime
from django.utils import timezone

# Create your models here.

class Students(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Subjects(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name

class Enrollment(models.Model):
    student = models.ForeignKey(Students,on_delete=models.CASCADE)
    subject = models.ForeignKey(Subjects,on_delete=models.CASCADE)
    grade = models.IntegerField()
    def __str__(self):
        return f"{self.student} - {self.subject}"
    
class Question(models.Model):
    question_text = models.CharField(max_length=200)
    def __str__(self):
        return self.question_text

class Choice(models.Model):
    quesstion = models.ForeignKey(Question,on_delete=models.CASCADE)
    choice_text = models.CharField(max_length=200)
    votes = models.IntegerField(default=0)

    def __str__(self):
        return self.choice_text
