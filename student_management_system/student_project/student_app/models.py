from django.db import models

class Students(models.Model):
    name = models.CharField(max_length=200)
    age = models.IntegerField()
    dept = models.CharField(max_length=100)
    grade = models.CharField(max_length=15)
    phone = models.CharField(max_length=10)

    def __str__(self):
        return self.name    
                   

































